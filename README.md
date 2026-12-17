<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa: escribir como persona, verificar como editor" width="100%">
</p>

<p align="center">
  <img alt="Licencia MIT" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 o superior, solo biblioteca estándar" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="Español editorial y agronómico" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="Citas APA 7" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="Pruebas" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**Método propio de la casa editorial de Lucas Mateo Tabares Franco** para
escribir en español como escribe una persona experta: natural, completo,
con la evidencia etiquetada, las dosis exactas y cero invento. Sirve para
libros, artículos, fichas de campo, guiones y cualquier texto agronómico o
editorial que deba entenderse a la primera y poder verificarse después.

Humanizar, en esta casa, no es disfrazar un texto ni burlar detectores. Es
lo contrario: quitar el relleno de plantilla, explicar las conexiones que
el telegrama esconde y dejar cada afirmación respaldada o marcada
**[por verificar]**, para que el lector decida con información y no con
adjetivos.

> Actualización 2026-12-13 (M-126): fork `iglm/humanizer` sincronizado a
> Humanizer 5.0.0. De upstream se integró solo lo compatible con esta
> casa —editar por voz y sentido sin meta de palabras y lenguaje llano
> sin fragmentos dramáticos manufacturados, ver patrones 9 y 10— y se
> descartó su formato de reescritura por defecto orientado a burlar
> detectores, porque aquí humanizar es explicar mejor, no disfrazar.

## Las reglas de la casa

| Regla | Qué significa en la práctica |
|---|---|
| Natural, largo cuando requiera | La extensión sigue al tema: completo donde hay sustancia o decisión, corto solo donde el asunto es corto de verdad. |
| Nunca telegráfico | Nada de fragmentos que obliguen a preguntar «¿qué es eso?»; la explicación completa es el producto. |
| Cero invento | Solo se cita lo abierto y leído; lo no comprobado va marcado [por verificar]. |
| Evidencia etiquetada | Experiencia del autor, literatura citada, práctica común o pendiente: cada afirmación dice su fuerza. |
| Dosis exactas | Cantidad, unidad, dilución o área, momento, frecuencia y compatibilidades. Sin dosis no hay recomendación. |
| Fichas de campo | Cuándo sí, cuándo no, cómo se prepara, qué esperar y qué precauciones guardar. |
| APA 7 | Referencias reales, títulos contrastados, DOI que resuelven, retractaciones declaradas. |
| Sin marcas si el encargo lo pide | Principio activo y tipo de producto; la marca solo cuando el encargo es sobre ella. |
| Productor ≠ verificador | Quien produce no se aprueba; otra persona o agente verifica contra la fuente y deja dictamen. |

## Qué trae este repositorio

- **[SKILL.md](SKILL.md)** — la habilidad completa, lista para usar con un
  agente o como guía de redacción humana: principios, voz, fichas de
  campo, citas APA 7 y flujo de trabajo.
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** — el
  catálogo de patrones que esta casa evita, cada uno con su arreglo.
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  las plantillas fijas de la casa (ficha de campo, dictamen de
  verificación y corrección de un error) bajo las reglas de hierro: sin
  prueba no hay completado, si no se sabe se consulta antes de inventar,
  el error se admite primero, lo corregido no se repite y jamás secretos
  en archivos.
- **[referencias/checklist.md](referencias/checklist.md)** — la lista de
  verificación previa a publicar, con los puntos que detienen la salida.
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — el mismo
  contenido en plantilla y en voz de la casa, con el porqué de cada cambio.
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** — un
  detector en Python de solo biblioteca estándar que señala frases
  telegráficas, muletillas, listas amontonadas, ritmo uniforme global y
  por párrafo, rayas encadenadas como conector (sin tocar el guion de
  rango de «18–24 °C» ni las rayas de diálogo con su acotación) y excesos de formato, con línea y arreglo
  sugerido. Con `--original` compara la reescritura contra el borrador
  y señala cifras perdidas, cifras nuevas sin respaldo y marcas
  [por verificar] borradas al humanizar. No envía el texto a ningún
  servicio y corre sin conexión.
- **[tests/](tests/)** — las pruebas del detector, ejecutables con
  `python -m unittest discover -s tests -v` sin instalar nada.

## Cómo se usa

```mermaid
flowchart TD
    A[Encargo: quién lee y para decidir qué] --> B[Reunir evidencia abierta y datos del lote]
    B --> C[Lo que falte queda marcado por verificar]
    C --> D[Borrador en voz natural y completa]
    D --> E[Detector de patrones: señalar, no sentenciar]
    E --> F{¿Hallazgos reales?}
    F -- Sí --> G[Reescribir esos pasajes]
    G --> E
    F -- No --> H[Verificación independiente]
    H --> I[Publicar con dictamen en verde]
```

El detector se usa así, sobre un archivo o desde la entrada estándar:

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

Su puntaje no dice si un texto «es de IA»: dice dónde suena a plantilla,
para que una persona editora lo reescriba con criterio.

## Verificación: quien produce no se aprueba

```mermaid
flowchart LR
    P[Productor: redacta el borrador] --> D[Detector de patrones]
    D --> V[Verificador distinto: cifras, dosis y citas contra la fuente]
    V --> Q{¿Dictamen en verde?}
    Q -- No, con observaciones --> R[Corregir solo el delta señalado]
    R --> V
    Q -- Sí --> S[Pieza lista para publicar]
    P -. nunca se aprueba a sí mismo .-> V
```

## Publicación

```mermaid
flowchart TD
    A[Dictamen del verificador en verde] --> B[Lista de verificación completa]
    B --> C{¿Algún punto crítico en no?}
    C -- Sí --> D[Corregir y re-verificar ese punto]
    D --> B
    C -- No --> E[Palabra de quien responde por la pieza]
    E --> F[Publicar con autoría completa]
    F --> G[Archivar fuente, dictamen y versión publicada]
```

## Autoría y licencia

Autor: **Lucas Mateo Tabares Franco**, ingeniero agrónomo y autor
editorial. Este método es diseño propio de su casa editorial: no copia
código ni textos de otros humanizadores, y se publica bajo licencia
[MIT](LICENSE) para que cualquiera lo use, lo adapte y lo comparta
citando la autoría.

Si lo aplicas a un texto tuyo y te sirve, la mejor retribución es la que
esta casa practica: publica también tu método, con evidencia y sin
telegramas.

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Cómo se usa; señala patrones de estilo, no dicta un veredicto definitivo de autoría. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*

## Crédito de origen

Gracias a **blader** y a los contribuidores de [Humanizer](https://github.com/blader/humanizer), del que se cosecharon ideas compatibles integradas con código y textos propios. Revisa la licencia del proyecto origen en su repositorio; este companion se publica bajo MIT sin copiar su código.

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>
