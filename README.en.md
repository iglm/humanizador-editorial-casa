<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa: write like a person, verify like an editor" width="100%">
</p>

<p align="center">
  <img alt="MIT license" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 or higher, standard library only" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="Editorial and agronomic Spanish" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="APA 7 citations" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**The in-house method of Lucas Mateo Tabares Franco's editorial house** for
writing in Spanish the way an expert person writes: natural, complete,
with labeled evidence, exact doses, and zero invention. It serves
books, articles, field sheets, scripts, and any agronomic or
editorial text that must be understood the first time and be verifiable afterward.

Humanizing, in this house, is not disguising a text or fooling detectors. It is
the opposite: removing template filler, explaining the connections that
the telegram hides, and leaving every claim backed or marked
**[to be verified]**, so the reader decides with information and not with
adjectives.

> Update 2026-12-13 (M-126): fork `iglm/humanizer` synced to
> Humanizer 5.0.0. From upstream only what is compatible with this
> house was integrated —editing by voice and meaning with no word target, and plain
> language without manufactured dramatic fragments, see patterns 9 and 10— and its
> default rewriting format aimed at fooling detectors was discarded,
> because here humanizing is explaining better, not disguising.

## The house rules

| Rule | What it means in practice |
|---|---|
| Natural, long when required | Length follows the topic: complete where there is substance or a decision, short only where the matter is truly short. |
| Never telegraphic | No fragments that force asking "what is that?"; the complete explanation is the product. |
| Zero invention | Only what was opened and read is cited; what is unchecked is marked [to be verified]. |
| Labeled evidence | Author's experience, cited literature, common practice, or pending: every claim states its strength. |
| Exact doses | Amount, unit, dilution or area, timing, frequency, and compatibilities. No dose, no recommendation. |
| Field sheets | When yes, when no, how it is prepared, what to expect, and what precautions to keep. |
| APA 7 | Real references, checked titles, DOIs that resolve, declared retractions. |
| No brands if the assignment asks so | Active ingredient and product type; the brand only when the assignment is about it. |
| Producer ≠ verifier | Whoever produces does not approve themselves; another person or agent verifies against the source and leaves a verdict. |

## What this repository brings

- **[SKILL.md](SKILL.md)** — the complete skill, ready to use with an
  agent or as a human writing guide: principles, voice, field
  sheets, APA 7 citations, and workflow.
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** — the
  catalog of patterns this house avoids, each with its fix.
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  the house's fixed templates (field sheet, verification
  verdict, and correction of an error) under the iron rules: without
  proof there is no completed, if it is not known it is consulted before inventing,
  the error is admitted first, what was corrected is not repeated, and never secrets
  in files.
- **[referencias/checklist.md](referencias/checklist.md)** — the pre-publication
  checklist, with the points that stop the release.
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — the same
  content in template and in the house voice, with the why of each change.
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** — a
  standard-library-only Python detector that flags telegraphic phrases,
  filler words, piled-up lists, uniform rhythm overall and
  per paragraph, chained dashes as connectors (without touching the range
  hyphen in "18–24 °C" or dialogue dashes with their stage direction), and format excesses, with line and suggested
  fix. With `--original` it compares the rewrite against the draft
  and flags lost figures, new figures without backing, and [to be verified] marks
  erased while humanizing. It sends the text to no
  service and runs offline.
- **[tests/](tests/)** — the detector's tests, runnable with
  `python -m unittest discover -s tests -v` without installing anything.

## How it is used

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

The detector is used like this, on a file or from standard input:

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

Its score does not say whether a text "is AI": it says where it sounds like a template,
so an editor can rewrite it with judgment.

## Verification: whoever produces does not approve themselves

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

## Publication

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

## Authorship and license

Author: **Lucas Mateo Tabares Franco**, agronomist and editorial
author. This method is his editorial house's own design: it copies no
code or texts from other humanizers, and is published under the
[MIT](LICENSE) license so anyone can use it, adapt it, and share it
citing the authorship.

If you apply it to a text of yours and it serves you, the best repayment is the one
this house practices: publish your method too, with evidence and without
telegrams.

---

*Closing (review 2026-12-13): active and maintained in-house. Use: follow How it is used; it flags style patterns, it does not dictate a definitive authorship verdict. No keys, tokens, or private data in this README; secrets live outside the repository, in the secure vault. Author: Lucas Mateo Tabares Franco.*

## Source credit

Thanks to **blader** and the contributors of [Humanizer](https://github.com/blader/humanizer), from which compatible ideas were harvested and integrated with our own code and texts. Check the source project's license in its repository; this companion is published under MIT without copying its code.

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
