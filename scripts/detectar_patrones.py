#!/usr/bin/env python3
"""Detector de patrones de escritura robótica en español editorial.

Herramienta propia de la casa editorial de Lucas Mateo Tabares Franco.
Solo usa la biblioteca estándar de Python: no envía el texto a ningún
servicio, no necesita claves y puede correr sin conexión.

El detector no decide si un texto «es de IA». Señala patrones concretos
—frases telegráficas, muletillas, listas amontonadas, uniformidad— para
que una persona editora los revise con criterio. Un puntaje alto es una
invitación a reescribir, no una sentencia.

Uso:
    python scripts/detectar_patrones.py borrador.md
    cat borrador.md | python scripts/detectar_patrones.py -
    python scripts/detectar_patrones.py borrador.md --json
    python scripts/detectar_patrones.py borrador.md --umbral 40
    python scripts/detectar_patrones.py reescrito.md --original borrador.md
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path

# Muletillas y fórmulas que delatan plantilla. No están prohibidas en
# absoluto: una aparición puede ser legítima; el problema es la repetición
# y el uso como relleno sin información nueva.
MULETILLAS: tuple[str, ...] = (
    "en el panorama actual",
    "en el mundo de hoy",
    "en la era digital",
    "es importante destacar",
    "cabe mencionar",
    "cabe destacar",
    "sin lugar a dudas",
    "juega un papel fundamental",
    "juega un papel crucial",
    "aprovecha el poder de",
    "sumérgete en",
    "en conclusión",
    "en resumen",
    "es fundamental",
    "es crucial",
    "revolucionario",
    "de vanguardia",
    "solución integral",
    "enfoque holístico",
    "potenciar al máximo",
    "llevar al siguiente nivel",
    "no solo",
    "sino también",
    "por otro lado",
    "en este sentido",
    "de esta manera",
    "asimismo",
    "además",
)

# Conectores cuyo abuso vuelve mecánica la prosa. Se cuentan aparte para
# no castigar un uso normal y sí señalar la cadena repetida.
CONECTORES_MECANICOS: tuple[str, ...] = (
    "además",
    "asimismo",
    "por otro lado",
    "en este sentido",
    "de esta manera",
    "por lo tanto",
    "en consecuencia",
)

_RE_ORACION = re.compile(r"[^.!?…\n]+[.!?…]+|[^.!?…\n]+$")
_RE_PALABRA = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+(?:[.,][0-9]+)?")
_RE_VINETA = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$")
_RE_ENCABEZADO = re.compile(r"^\s{0,3}#{1,6}\s+")
_RE_NEGRITA = re.compile(r"\*\*[^*]+\*\*")
# Lo citado entre comillas angulares o en bloque de cita es material de
# ejemplo, no voz del autor: no debe contar como patrón propio.
_RE_CITA_ENTRECOMILLADA = re.compile(r"«[^»]*»")


@dataclass
class Hallazgo:
    """Un patrón concreto encontrado, con su ubicación y su arreglo."""

    tipo: str
    linea: int
    fragmento: str
    sugerencia: str
    peso: int


@dataclass
class Informe:
    """Resultado completo del análisis de un texto."""

    puntaje: int
    veredicto: str
    palabras: int
    oraciones: int
    lineas: int
    hallazgos: list[Hallazgo] = field(default_factory=list)

    def a_diccionario(self) -> dict:
        datos = asdict(self)
        return datos


def _palabras(texto: str) -> list[str]:
    return _RE_PALABRA.findall(texto)


def _oraciones_con_linea(lineas: list[str]) -> list[tuple[int, str]]:
    """Devuelve (número de línea, oración) ignorando encabezados y código.

    Las líneas de un mismo párrafo se unen antes de partir en oraciones,
    porque un texto envuelto a 80 columnas no tiene una oración por línea.
    Las etiquetas sueltas en negrita («**Antes:**») no son oraciones.
    """
    resultado: list[tuple[int, str]] = []
    parrafo: list[str] = []
    linea_inicio = 1
    en_codigo = False

    def cerrar_parrafo() -> None:
        if not parrafo:
            return
        texto = " ".join(parrafo).replace("**", "")
        for coincidencia in _RE_ORACION.finditer(texto):
            oracion = coincidencia.group(0).strip(" -*+")
            if len(_palabras(oracion)) >= 2 and not oracion.endswith(":"):
                resultado.append((linea_inicio, oracion))
        parrafo.clear()

    for numero, linea in enumerate(lineas, start=1):
        if linea.strip().startswith("```"):
            cerrar_parrafo()
            en_codigo = not en_codigo
            continue
        if en_codigo or _RE_ENCABEZADO.match(linea) or linea.lstrip().startswith(">"):
            cerrar_parrafo()
            continue
        if not linea.strip():
            cerrar_parrafo()
            continue
        vineta = _RE_VINETA.match(linea)
        if vineta:
            cerrar_parrafo()
            parrafo.append(vineta.group(1).strip())
            linea_inicio = numero
            cerrar_parrafo()
            continue
        if not parrafo:
            linea_inicio = numero
        parrafo.append(linea.strip())
    cerrar_parrafo()
    return resultado


def _detectar_muletillas(lineas: list[str]) -> list[Hallazgo]:
    hallazgos: list[Hallazgo] = []
    conteo: dict[str, int] = {}
    for numero, linea in enumerate(lineas, start=1):
        if linea.lstrip().startswith(">"):
            continue
        baja = _RE_CITA_ENTRECOMILLADA.sub("", linea).lower()
        for muletilla in MULETILLAS:
            if muletilla in baja:
                conteo[muletilla] = conteo.get(muletilla, 0) + baja.count(muletilla)
                # La primera aparición se anota suave; la repetida pesa más.
                peso = 3 if conteo[muletilla] == 1 else 6
                hallazgos.append(
                    Hallazgo(
                        tipo="muletilla",
                        linea=numero,
                        fragmento=muletilla,
                        sugerencia=(
                            "Pregunta qué información nueva aporta. Si ninguna, "
                            "borra la fórmula y deja el hecho concreto."
                        ),
                        peso=peso,
                    )
                )
    return hallazgos


def _detectar_telegraficas(oraciones: list[tuple[int, str]]) -> list[Hallazgo]:
    """Frases tan cortas y seguidas que el texto suena a telegrama."""
    hallazgos: list[Hallazgo] = []
    if len(oraciones) < 4:
        return hallazgos
    cortas = [(n, o) for n, o in oraciones if len(_palabras(o)) <= 5]
    proporcion = len(cortas) / len(oraciones)
    if proporcion >= 0.35:
        for numero, oracion in cortas[:8]:
            hallazgos.append(
                Hallazgo(
                    tipo="frase_telegráfica",
                    linea=numero,
                    fragmento=oracion,
                    sugerencia=(
                        "Une esta idea con la anterior o la siguiente y explica "
                        "el porqué: el lector no debe adivinar la conexión."
                    ),
                    peso=4,
                )
            )
    return hallazgos


def _detectar_listas_amontonadas(lineas: list[str]) -> list[Hallazgo]:
    """Bloques largos de viñetas cortas que sustituyen a la explicación."""
    hallazgos: list[Hallazgo] = []
    bloque: list[tuple[int, str]] = []

    def cerrar(bloque_actual: list[tuple[int, str]]) -> None:
        if len(bloque_actual) >= 6:
            cortas = sum(1 for _, t in bloque_actual if len(_palabras(t)) <= 6)
            if cortas / len(bloque_actual) >= 0.6:
                hallazgos.append(
                    Hallazgo(
                        tipo="lista_amontonada",
                        linea=bloque_actual[0][0],
                        fragmento=f"{len(bloque_actual)} viñetas seguidas, {cortas} muy cortas",
                        sugerencia=(
                            "Convierte el bloque en prosa que explique relaciones, "
                            "o deja solo la lista que de verdad sea un inventario."
                        ),
                        peso=10,
                    )
                )

    for numero, linea in enumerate(lineas, start=1):
        coincidencia = _RE_VINETA.match(linea)
        if coincidencia:
            bloque.append((numero, coincidencia.group(1)))
        else:
            cerrar(bloque)
            bloque = []
    cerrar(bloque)
    return hallazgos


def _detectar_uniformidad(oraciones: list[tuple[int, str]]) -> list[Hallazgo]:
    """Oraciones todas del mismo largo: ritmo de metrónomo."""
    longitudes = [len(_palabras(o)) for _, o in oraciones]
    if len(longitudes) < 8:
        return []
    media = statistics.mean(longitudes)
    if media == 0:
        return []
    variacion = statistics.pstdev(longitudes) / media
    if variacion < 0.28:
        return [
            Hallazgo(
                tipo="ritmo_uniforme",
                linea=oraciones[0][0],
                fragmento=f"longitud media {media:.1f} palabras, variación {variacion:.2f}",
                sugerencia=(
                    "Alterna una frase breve de remate con oraciones largas que "
                    "desarrollen la idea; la prosa humana respira irregular."
                ),
                peso=8,
            )
        ]
    return []


def _detectar_ritmo_plano_por_parrafo(
    oraciones: list[tuple[int, str]],
) -> list[Hallazgo]:
    """Párrafos de 3+ oraciones con longitudes casi idénticas.

    Adaptación de la idea del PR #370 de blader/humanizer (medir el ritmo
    por párrafo, no solo en el texto completo): un párrafo plano se pierde
    en el promedio global si el resto del texto varía. Se agrupa por la
    línea de inicio que ya trae cada oración.
    """
    por_parrafo: dict[int, list[int]] = {}
    for numero, oracion in oraciones:
        por_parrafo.setdefault(numero, []).append(len(_palabras(oracion)))
    hallazgos: list[Hallazgo] = []
    for numero, longitudes in sorted(por_parrafo.items()):
        if len(longitudes) < 3:
            continue
        dispersion = statistics.pstdev(longitudes)
        if dispersion < 4:
            media = statistics.mean(longitudes)
            hallazgos.append(
                Hallazgo(
                    tipo="ritmo_plano_parrafo",
                    linea=numero,
                    fragmento=(
                        f"{len(longitudes)} oraciones, media {media:.1f} "
                        f"palabras, dispersión {dispersion:.1f}"
                    ),
                    sugerencia=(
                        "Rompe el metrónomo de este párrafo: una frase breve "
                        "de remate y otra que desarrolle con sus causas."
                    ),
                    peso=6,
                )
            )
    return hallazgos


def _detectar_excesos_de_formato(lineas: list[str], palabras: int) -> list[Hallazgo]:
    hallazgos: list[Hallazgo] = []
    texto = "\n".join(lineas)
    negritas = len(_RE_NEGRITA.findall(texto))
    if palabras and negritas / max(palabras / 100, 1) > 4:
        hallazgos.append(
            Hallazgo(
                tipo="exceso_negritas",
                linea=1,
                fragmento=f"{negritas} negritas en {palabras} palabras",
                sugerencia="Deja en negrita solo lo que el ojo debe encontrar al escanear.",
                peso=6,
            )
        )
    encabezados = sum(1 for linea in lineas if _RE_ENCABEZADO.match(linea))
    utiles = sum(1 for linea in lineas if linea.strip())
    if utiles >= 12 and encabezados / utiles > 0.3:
        hallazgos.append(
            Hallazgo(
                tipo="exceso_encabezados",
                linea=1,
                fragmento=f"{encabezados} encabezados en {utiles} líneas útiles",
                sugerencia="Un encabezado por sección real; el resto, transición en prosa.",
                peso=6,
            )
        )
    conectores = sum(texto.lower().count(c) for c in CONECTORES_MECANICOS)
    if palabras >= 200 and conectores / (palabras / 100) > 2.5:
        hallazgos.append(
            Hallazgo(
                tipo="conectores_mecánicos",
                linea=1,
                fragmento=f"{conectores} conectores de plantilla en {palabras} palabras",
                sugerencia="Sustituye conectores por la relación real: causa, contraste, ejemplo.",
                peso=7,
            )
        )
    return hallazgos


def _detectar_rayas_conectoras(lineas: list[str]) -> list[Hallazgo]:
    """La raya usada como conector en cadena, no la notación técnica.

    En español la raya (—) es legítima para incisos y diálogo, y el guion
    corto de rango (18–24 °C, pp. 12–18, 2020–2024) es notación correcta
    que jamás se toca. Lo que delata plantilla es encadenar incisos con
    raya en cada frase para no decidir la relación entre las ideas.
    La raya de diálogo al inicio de línea no cuenta.
    """
    total = 0
    primera = 1
    for numero, linea in enumerate(lineas, start=1):
        if linea.lstrip().startswith(">"):
            continue
        contenido = linea.lstrip()
        if contenido.startswith("—"):
            # Línea de diálogo: la raya inicial y las de la acotación
            # («—No voy —dijo— mañana») son puntuación legítima del
            # español, no conector de plantilla. No se cuenta ninguna.
            continue
        cuenta = contenido.count("—")
        if cuenta and total == 0:
            primera = numero
        total += cuenta
    if total >= 4:
        return [
            Hallazgo(
                tipo="raya_conectora",
                linea=primera,
                fragmento=f"{total} rayas (—) como conector en el texto",
                sugerencia=(
                    "Sustituye la cadena de incisos por la relación real "
                    "(causa, contraste, ejemplo) o por comas y paréntesis. "
                    "No toques el guion de rango en cifras como 18–24 °C "
                    "ni pp. 12–18: eso es notación, no conector."
                ),
                peso=6,
            )
        ]
    return []


_RE_CIFRA = re.compile(r"\d+(?:[.,]\d+)?")


def _cifras(texto: str) -> Counter:
    """Cifras normalizadas: 5,5 y 5.5 son la misma cifra."""
    return Counter(c.replace(",", ".") for c in _RE_CIFRA.findall(texto))


def comparar_textos(original: str, reescrito: str) -> dict:
    """Comprueba que humanizar no pierda dosis ni suba la evidencia.

    Reescribir puede cambiar cada palabra, pero no puede hacer
    desaparecer una cifra (una dosis, un rango, un año citado) ni borrar
    una marca [por verificar] para que el texto parezca más seguro de lo
    que la evidencia permite. Las cifras nuevas también se señalan,
    porque una cifra que aparece al reescribir es un invento hasta que
    se demuestre lo contrario.
    """
    cifras_original = _cifras(original)
    cifras_reescrito = _cifras(reescrito)
    perdidas = sorted((cifras_original - cifras_reescrito).elements())
    nuevas = sorted((cifras_reescrito - cifras_original).elements())
    pv_original = original.lower().count("[por verificar")
    pv_reescrito = reescrito.lower().count("[por verificar")
    alertas: list[str] = []
    if perdidas:
        alertas.append(
            "Cifras del original que ya no están en la reescritura: "
            + ", ".join(perdidas)
            + ". Si eran dosis, rangos o años citados, la reescritura "
            "perdió información: restáuralas o justifica cada una."
        )
    if nuevas:
        alertas.append(
            "Cifras nuevas que no estaban en el original: "
            + ", ".join(nuevas)
            + ". Toda cifra nueva necesita fuente abierta o marca "
            "[por verificar]; si no, es invento."
        )
    if pv_reescrito < pv_original:
        alertas.append(
            f"Marcas [por verificar]: {pv_original} en el original y "
            f"{pv_reescrito} en la reescritura. Humanizar no convierte "
            "lo pendiente en probado: la marca solo se retira con la "
            "fuente o la medición en la mano."
        )
    return {
        "cifras_perdidas": perdidas,
        "cifras_nuevas": nuevas,
        "por_verificar_original": pv_original,
        "por_verificar_reescrito": pv_reescrito,
        "alertas": alertas,
    }




def analizar(texto: str) -> Informe:
    """Analiza un texto y devuelve puntaje, veredicto y hallazgos."""
    lineas = texto.splitlines()
    palabras = len(_palabras(texto))
    oraciones = _oraciones_con_linea(lineas)

    hallazgos: list[Hallazgo] = []
    hallazgos += _detectar_muletillas(lineas)
    hallazgos += _detectar_telegraficas(oraciones)
    hallazgos += _detectar_listas_amontonadas(lineas)
    hallazgos += _detectar_uniformidad(oraciones)
    hallazgos += _detectar_ritmo_plano_por_parrafo(oraciones)
    hallazgos += _detectar_rayas_conectoras(lineas)
    hallazgos += _detectar_excesos_de_formato(lineas, palabras)
    hallazgos.sort(key=lambda h: (h.linea, h.tipo))

    puntaje = min(100, sum(h.peso for h in hallazgos))
    if palabras == 0:
        veredicto = "sin texto que analizar"
    elif puntaje < 15:
        veredicto = "suena natural; revisión humana normal"
    elif puntaje < 40:
        veredicto = "hay patrones de plantilla; reescribir los hallazgos"
    elif puntaje < 70:
        veredicto = "suena a plantilla; reescritura de fondo antes de publicar"
    else:
        veredicto = "telegrama de plantilla; no publicar sin rehacer el texto"

    return Informe(
        puntaje=puntaje,
        veredicto=veredicto,
        palabras=palabras,
        oraciones=len(oraciones),
        lineas=len(lineas),
        hallazgos=hallazgos,
    )


def _informe_legible(informe: Informe) -> str:
    partes = [
        f"Puntaje de patrones robóticos: {informe.puntaje}/100",
        f"Veredicto: {informe.veredicto}",
        f"Texto: {informe.palabras} palabras, {informe.oraciones} oraciones, "
        f"{informe.lineas} líneas.",
    ]
    if informe.hallazgos:
        partes.append("\nHallazgos (línea · tipo · fragmento → arreglo):")
        for h in informe.hallazgos:
            partes.append(f"- L{h.linea} · {h.tipo} · «{h.fragmento}» → {h.sugerencia}")
    else:
        partes.append("\nSin hallazgos. Igual lo lee una persona antes de publicar.")
    return "\n".join(partes)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Detecta patrones de escritura robótica en español editorial."
    )
    parser.add_argument("archivo", help="Ruta del texto, o - para leer de stdin")
    parser.add_argument("--json", action="store_true", help="Salida en JSON")
    parser.add_argument(
        "--original",
        default=None,
        help=(
            "Ruta del texto original: compara cifras y marcas "
            "[por verificar] contra la reescritura y sale con código 1 "
            "si se perdió una cifra o una marca"
        ),
    )
    parser.add_argument(
        "--umbral",
        type=int,
        default=None,
        help="Si el puntaje supera este valor, salir con código 1 (para CI)",
    )
    args = parser.parse_args(argv)

    if args.archivo == "-":
        texto = sys.stdin.read()
    else:
        texto = Path(args.archivo).read_text(encoding="utf-8")

    informe = analizar(texto)
    comparacion = None
    if args.original:
        original = Path(args.original).read_text(encoding="utf-8")
        comparacion = comparar_textos(original, texto)
    if args.json:
        datos = informe.a_diccionario()
        if comparacion is not None:
            datos["comparacion"] = comparacion
        print(json.dumps(datos, ensure_ascii=False, indent=2))
    else:
        print(_informe_legible(informe))
        if comparacion is not None:
            if comparacion["alertas"]:
                print("\nComparación con el original (preservar, no adornar):")
                for alerta in comparacion["alertas"]:
                    print(f"- {alerta}")
            else:
                print(
                    "\nComparación con el original: cifras y marcas "
                    "[por verificar] preservadas."
                )

    if args.umbral is not None and informe.puntaje > args.umbral:
        return 1
    if comparacion is not None and (
        comparacion["cifras_perdidas"]
        or comparacion["por_verificar_reescrito"]
        < comparacion["por_verificar_original"]
    ):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
