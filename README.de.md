<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa: schreiben wie ein Mensch, prüfen wie ein Herausgeber" width="100%">
</p>

<p align="center">
  <img alt="MIT-Lizenz" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 oder höher, nur Standardbibliothek" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="Redaktionelles und agronomisches Spanisch" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="APA-7-Zitate" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**Eigene Methode des Verlagshauses von Lucas Mateo Tabares Franco**, um
auf Spanisch zu schreiben, wie eine sachkundige Person schreibt: natürlich, vollständig,
mit gekennzeichneten Belegen, exakten Dosierungen und null Erfindung. Sie dient
Büchern, Artikeln, Feldblättern, Drehbüchern und jedem agronomischen oder
redaktionellen Text, der beim ersten Lesen verstanden und danach verifiziert werden können muss.

Humanisieren heißt in diesem Haus nicht, einen Text zu verkleiden oder Detektoren zu täuschen. Es ist
das Gegenteil: Vorlagen-Füllmaterial entfernen, die Verbindungen erklären, die
das Telegramm verbirgt, und jede Behauptung gestützt oder markiert
**[zu verifizieren]** lassen, damit der Leser mit Information entscheidet und nicht mit
Adjektiven.

> Aktualisierung 2026-12-13 (M-126): Fork `iglm/humanizer` mit
> Humanizer 5.0.0 synchronisiert. Von Upstream wurde nur das mit diesem
> Haus Kompatible integriert —Editieren nach Stimme und Sinn ohne Wortziel und schlichte
> Sprache ohne hergestellte dramatische Fragmente, siehe Muster 9 und 10— und sein
> standardmäßiges Umschreibformat zum Täuschen von
> Detektoren verworfen, weil Humanisieren hier besser erklären heißt, nicht verkleiden.

## Die Hausregeln

| Regel | Was sie in der Praxis bedeutet |
|---|---|
| Natürlich, lang, wenn nötig | Die Länge folgt dem Thema: vollständig, wo Substanz oder Entscheidung ist, kurz nur, wo die Sache wirklich kurz ist. |
| Niemals telegrafisch | Keine Fragmente, die zu „Was ist das?“ zwingen; die vollständige Erklärung ist das Produkt. |
| Null Erfindung | Zitiert wird nur Geöffnetes und Gelesenes; Ungeprüftes wird [zu verifizieren] markiert. |
| Gekennzeichnete Belege | Erfahrung des Autors, zitierte Literatur, übliche Praxis oder ausstehend: Jede Behauptung nennt ihre Stärke. |
| Exakte Dosierungen | Menge, Einheit, Verdünnung oder Fläche, Zeitpunkt, Häufigkeit und Verträglichkeiten. Ohne Dosierung keine Empfehlung. |
| Feldblätter | Wann ja, wann nein, wie es zubereitet wird, was zu erwarten ist und welche Vorsichtsmaßnahmen zu wahren sind. |
| APA 7 | Echte Referenzen, geprüfte Titel, auflösende DOIs, erklärte Rücknahmen. |
| Keine Marken, wenn der Auftrag es verlangt | Wirkstoff und Produkttyp; die Marke nur, wenn der Auftrag über sie geht. |
| Produzent ≠ Verifizierer | Wer produziert, genehmigt sich nicht selbst; eine andere Person oder ein Agent verifiziert gegen die Quelle und hinterlässt ein Urteil. |

## Was dieses Repository bringt

- **[SKILL.md](SKILL.md)** — die vollständige Fähigkeit, bereit zur Nutzung mit einem
  Agenten oder als menschliche Schreibanleitung: Prinzipien, Stimme, Feld-
  blätter, APA-7-Zitate und Arbeitsablauf.
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** — der
  Katalog der Muster, die dieses Haus meidet, jedes mit seiner Korrektur.
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  die festen Vorlagen des Hauses (Feldblatt, Verifikations-
  urteil und Korrektur eines Fehlers) unter den eisernen Regeln: ohne
  Beweis kein Fertig, wenn man es nicht weiß, wird konsultiert, bevor erfunden wird,
  der Fehler wird zuerst zugegeben, Korrigiertes wird nicht wiederholt und niemals Geheimnisse
  in Dateien.
- **[referencias/checklist.md](referencias/checklist.md)** — die Checkliste
  vor der Veröffentlichung, mit den Punkten, die den Ausgang stoppen.
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — derselbe
  Inhalt als Vorlage und in der Hausstimme, mit dem Warum jeder Änderung.
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** — ein
  Python-Detektor nur mit Standardbibliothek, der telegrafische Sätze,
  Füllwörter, angehäufte Listen, gleichförmigen Rhythmus insgesamt und
  pro Absatz, verkettete Gedankenstriche als Verbinder (ohne den Bereichs-
  strich von „18–24 °C“ oder Dialogstriche mit ihrer Regieanweisung anzutasten) und Formatexzesse anzeigt, mit Zeile und vorgeschlagener
  Korrektur. Mit `--original` vergleicht er die Umschreibung mit dem Entwurf
  und zeigt verlorene Zahlen, neue Zahlen ohne Stütze und beim Humanisieren
  gelöschte [zu verifizieren]-Marken an. Er sendet den Text an keinen
  Dienst und läuft offline.
- **[tests/](tests/)** — die Tests des Detektors, ausführbar mit
  `python -m unittest discover -s tests -v`, ohne etwas zu installieren.

## Wie es genutzt wird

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

Der Detektor wird so genutzt, über eine Datei oder von der Standardeingabe:

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

Seine Punktzahl sagt nicht, ob ein Text „von KI ist“: Sie sagt, wo er nach Vorlage klingt,
damit eine herausgebende Person ihn mit Urteil umschreibt.

## Verifikation: Wer produziert, genehmigt sich nicht selbst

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

## Veröffentlichung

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

## Urheberschaft und Lizenz

Autor: **Lucas Mateo Tabares Franco**, Agraringenieur und redaktioneller
Autor. Diese Methode ist eigenes Design seines Verlagshauses: Sie kopiert weder
Code noch Texte anderer Humanisierer und wird unter
[MIT](LICENSE)-Lizenz veröffentlicht, damit jeder sie nutzt, anpasst und teilt,
unter Nennung der Urheberschaft.

Wenn du sie auf einen eigenen Text anwendest und sie dir dient, ist die beste Vergütung die, die
dieses Haus praktiziert: Veröffentliche auch deine Methode, mit Belegen und ohne
Telegramme.

---

*Abschluss (Überprüfung 2026-12-13): aktiv und vom Haus gepflegt. Nutzung: „Wie es genutzt wird“ folgen; er zeigt Stilmuster an, diktiert kein endgültiges Urheberschaftsurteil. Keine Schlüssel, Token oder privaten Daten in diesem README; Geheimnisse leben außerhalb des Repositorys im sicheren Tresor. Autor: Lucas Mateo Tabares Franco.*

## Quellenangabe

Dank an **blader** und die Beitragenden von [Humanizer](https://github.com/blader/humanizer), von dem kompatible Ideen geerntet und mit eigenem Code und eigenen Texten integriert wurden. Prüfe die Lizenz des Ursprungsprojekts in seinem Repository; dieser Companion wird unter MIT veröffentlicht, ohne seinen Code zu kopieren.

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist unter seiner Lizenz kostenlos und Open Source und wird es bleiben. Wenn es dir nützlich ist und du die Arbeit von Lucas Mateo Tabares Franco unterstützen möchtest, kannst du freiwillig spenden. Eine Spende ist keine Voraussetzung für die Nutzung, kauft keine Funktionen oder keinen Support und ändert die Lizenz nicht.

- **Binance Pay ID (Binance-UID):** `73300140`

<details>
<summary>Kryptowährungs-Spende</summary>

- **USDT (BEP20- / BNB-Smart-Chain-Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron- / TRC20-Netzwerk; Mindesteinzahlung >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwende nur das für jeden Vermögenswert angegebene Netzwerk; das Senden über ein anderes Netzwerk kann zum Verlust der Mittel führen.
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
