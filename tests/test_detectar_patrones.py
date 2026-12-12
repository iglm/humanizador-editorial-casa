"""Pruebas del detector de patrones robóticos.

Se ejecutan con la biblioteca estándar, sin instalar nada:

    python -m unittest discover -s tests -v

También corren con pytest si está disponible.
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))

from detectar_patrones import analizar, comparar_textos  # noqa: E402

TEXTO_NATURAL = """\
El cafetal de la parte alta respondió mejor de lo que esperábamos después
de las lluvias de octubre, y la explicación está en el suelo: la hojarasca
que dejamos sin retirar conservó la humedad durante casi dos semanas, de
modo que las raíces nuevas encontraron agua y nutrientes justo cuando el
árbol empezaba a llenar el grano. En el lote vecino, donde barrieron la
hojarasca por costumbre, el estrés se notó en las hojas del tercio medio.
La lección práctica es sencilla de contar y difícil de sostener cuando
falta mano de obra: cubrir el suelo cuesta jornales hoy y ahorra
fertilizante mañana, y ese intercambio hay que explicarlo con números
del propio lote, no con promesas de catálogo.
"""

TEXTO_PLANTILLA = """\
En el panorama actual, es importante destacar que el café es fundamental.
Cabe mencionar que, sin lugar a dudas, juega un papel fundamental.
En la era digital, además, es crucial potenciar al máximo la producción.
Por otro lado, asimismo, es importante destacar la solución integral.
En conclusión, en resumen, hay que llevar al siguiente nivel el cultivo.
"""

TEXTO_TELEGRAMA = """\
Suelo seco. Raíz débil. Hoja amarilla. Grano vano. Cosecha mala.
Precio bajo. Deuda alta. Familia preocupada. Nadie explica nada.
"""

TEXTO_LISTA = """\
Recomendaciones para el lote:

- Revisar suelo
- Aplicar abono
- Podar ramas
- Controlar broca
- Regar temprano
- Cosechar maduro
- Secar bien
- Vender caro
"""


class TestDetector(unittest.TestCase):
    def test_texto_natural_puntaje_bajo(self):
        informe = analizar(TEXTO_NATURAL)
        self.assertLess(informe.puntaje, 15, informe)
        self.assertGreater(informe.palabras, 80)

    def test_muletillas_detectadas(self):
        informe = analizar(TEXTO_PLANTILLA)
        tipos = {h.tipo for h in informe.hallazgos}
        self.assertIn("muletilla", tipos)
        self.assertGreaterEqual(informe.puntaje, 40)
        fragmentos = {h.fragmento for h in informe.hallazgos}
        self.assertIn("en el panorama actual", fragmentos)
        self.assertIn("es importante destacar", fragmentos)

    def test_frases_telegraficas(self):
        informe = analizar(TEXTO_TELEGRAMA)
        tipos = {h.tipo for h in informe.hallazgos}
        self.assertIn("frase_telegráfica", tipos)

    def test_lista_amontonada(self):
        informe = analizar(TEXTO_LISTA)
        tipos = {h.tipo for h in informe.hallazgos}
        self.assertIn("lista_amontonada", tipos)

    def test_lista_corta_legitima_no_castigada(self):
        texto = (
            "Para la mezcla se necesitan tres cosas concretas y nada más:\n"
            "- 250 g de leonardita molida\n"
            "- 41 g de hidróxido de potasio\n"
            "- 1 litro de agua limpia\n"
            "Con eso basta para la prueba de frasco que se describe enseguida, "
            "porque el objetivo es observar la disolución y no preparar todavía "
            "el volumen completo que se aplicará en el lote de ensayo.\n"
        )
        informe = analizar(texto)
        tipos = {h.tipo for h in informe.hallazgos}
        self.assertNotIn("lista_amontonada", tipos)

    def test_muletilla_citada_como_ejemplo_no_cuenta(self):
        texto = (
            "La fórmula «en el panorama actual, es importante destacar» se cita "
            "aquí solo como ejemplo de lo que no se debe escribir, porque el "
            "lector necesita ver el patrón para reconocerlo en su borrador.\n"
            "> En conclusión, cabe mencionar que es fundamental.\n"
        )
        informe = analizar(texto)
        tipos = {h.tipo for h in informe.hallazgos}
        self.assertNotIn("muletilla", tipos)

    def test_texto_vacio(self):
        informe = analizar("")
        self.assertEqual(informe.palabras, 0)
        self.assertEqual(informe.puntaje, 0)

    def test_hallazgos_con_linea_y_sugerencia(self):
        informe = analizar(TEXTO_PLANTILLA)
        for hallazgo in informe.hallazgos:
            self.assertGreaterEqual(hallazgo.linea, 1)
            self.assertTrue(hallazgo.sugerencia)
            self.assertTrue(hallazgo.fragmento)

    def test_cli_json_y_umbral(self):
        proceso = subprocess.run(
            [
                sys.executable,
                str(RAIZ / "scripts" / "detectar_patrones.py"),
                "-",
                "--json",
                "--umbral",
                "10",
            ],
            input=TEXTO_PLANTILLA,
            capture_output=True,
            text=True,
            check=False,
        )
        # Supera el umbral: la CLI debe avisar con código 1 para CI.
        self.assertEqual(proceso.returncode, 1, proceso.stderr)
        datos = json.loads(proceso.stdout)
        self.assertIn("puntaje", datos)
        self.assertIn("hallazgos", datos)
        self.assertGreater(datos["puntaje"], 10)

    def test_cli_texto_limpio_codigo_cero(self):
        proceso = subprocess.run(
            [
                sys.executable,
                str(RAIZ / "scripts" / "detectar_patrones.py"),
                "-",
                "--umbral",
                "40",
            ],
            input=TEXTO_NATURAL,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proceso.returncode, 0, proceso.stderr)
        self.assertIn("Puntaje", proceso.stdout)


    def test_ritmo_plano_por_parrafo(self):
        plano = (
            "El suelo retiene el agua de la lluvia en el lote alto. "
            "La raíz aprovecha la humedad durante las semanas secas. "
            "El grano llena mejor cuando el árbol no sufre sed. "
            "La cosecha mejora si el manejo sostiene esa humedad.\n\n"
            "Y eso, contado en jornales y en kilos por hectárea, es lo que "
            "convence al productor que duda, porque su propio lote ya le "
            "mostró la diferencia entre barrer la hojarasca y dejarla "
            "cubriendo el suelo durante todo el verano seco del año.\n"
        )
        tipos = {h.tipo for h in analizar(plano).hallazgos}
        self.assertIn("ritmo_plano_parrafo", tipos)

    def test_parrafo_variado_no_es_plano(self):
        tipos = {h.tipo for h in analizar(TEXTO_NATURAL).hallazgos}
        self.assertNotIn("ritmo_plano_parrafo", tipos)

    def test_rangos_numericos_no_son_raya_conectora(self):
        texto = (
            "Con temperaturas de 18–24 °C y un pH de 5,5–6,5, el café "
            "aprovecha mejor el nitrógeno disponible en el suelo del lote. "
            "Se recomienda aplicar entre 80–120 g por planta, según el "
            "análisis de suelo de cada parcela (pp. 12–18 de la guía, "
            "datos de 2020–2024).\n"
        )
        tipos = {h.tipo for h in analizar(texto).hallazgos}
        self.assertNotIn("raya_conectora", tipos)

    def test_cadena_de_rayas_detectada(self):
        texto = (
            "El suelo —que estaba seco— perdió humedad —como era de "
            "esperar— y la raíz —ya débil— dejó de crecer —sin aviso— "
            "durante semanas enteras del verano en el lote alto.\n"
        )
        tipos = {h.tipo for h in analizar(texto).hallazgos}
        self.assertIn("raya_conectora", tipos)

    def test_dialogo_con_raya_no_castigado(self):
        texto = (
            "—El suelo guardó humedad dos semanas —dijo el productor "
            "mirando el lote alto con calma.\n"
            "—Entonces el llenado de grano tiene explicación —respondió "
            "el técnico mientras revisaba las hojas del tercio medio.\n"
        )
        tipos = {h.tipo for h in analizar(texto).hallazgos}
        self.assertNotIn("raya_conectora", tipos)

    def test_dialogo_largo_con_acotaciones_no_castigado(self):
        texto = (
            "—El suelo guardó humedad dos semanas —dijo el productor "
            "mirando el lote alto con calma—. Mañana revisamos el llenado.\n"
            "—Entonces el grano tiene explicación —respondió el técnico "
            "mientras revisaba las hojas—. Lo anoto en la ficha del lote.\n"
            "—Apliqué 80–120 g por planta —contó el productor—, con "
            "temperaturas de 18–24 °C durante toda la semana de aplicación.\n"
            "—Perfecto —cerró el técnico—, así el rango técnico y el "
            "diálogo quedan intactos en la ficha de campo del cafetal.\n"
        )
        tipos = {h.tipo for h in analizar(texto).hallazgos}
        self.assertNotIn("raya_conectora", tipos)

    def test_comparar_detecta_dosis_perdida_y_marca_borrada(self):
        comparacion = comparar_textos(
            "Aplicar 80–120 g por planta con pH de 5,5 [por verificar].",
            "Aplicar una dosis adecuada por planta con pH de 5.5.",
        )
        self.assertEqual(comparacion["cifras_perdidas"], ["120", "80"])
        self.assertEqual(comparacion["por_verificar_original"], 1)
        self.assertEqual(comparacion["por_verificar_reescrito"], 0)
        self.assertTrue(comparacion["alertas"])

    def test_comparar_preservando_cifras_sin_alertas(self):
        comparacion = comparar_textos(
            "Aplicar 80–120 g por planta [por verificar en cada lote].",
            "En cada planta se aplican entre 80 y 120 g, según el análisis "
            "del lote [por verificar en cada lote].",
        )
        self.assertEqual(comparacion["alertas"], [])

    def test_comparar_cifra_nueva_es_alerta(self):
        comparacion = comparar_textos(
            "El rendimiento mejoró con la cobertura del suelo.",
            "El rendimiento subió 37 % con la cobertura del suelo.",
        )
        self.assertEqual(comparacion["cifras_nuevas"], ["37"])
        self.assertTrue(comparacion["alertas"])



if __name__ == "__main__":
    unittest.main()
