<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa : écrire comme une personne, vérifier comme un éditeur" width="100%">
</p>

<p align="center">
  <img alt="Licence MIT" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 ou supérieur, bibliothèque standard seulement" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="Espagnol éditorial et agronomique" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="Citations APA 7" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**Méthode propre de la maison éditoriale de Lucas Mateo Tabares Franco** pour
écrire en espagnol comme écrit une personne experte : naturel, complet,
avec les preuves étiquetées, les doses exactes et zéro invention. Elle sert aux
livres, articles, fiches de terrain, scripts et tout texte agronomique ou
éditorial qui doit se comprendre du premier coup et pouvoir se vérifier ensuite.

Humaniser, dans cette maison, ce n'est pas déguiser un texte ni tromper des détecteurs. C'est
le contraire : retirer le remplissage de modèle, expliquer les connexions que
le télégramme cache et laisser chaque affirmation étayée ou marquée
**[à vérifier]**, pour que le lecteur décide avec de l'information et non avec des
adjectifs.

> Mise à jour 2026-12-13 (M-126) : fork `iglm/humanizer` synchronisé sur
> Humanizer 5.0.0. De l'amont, seul ce qui est compatible avec cette
> maison a été intégré —éditer par la voix et le sens sans objectif de mots, et langage simple
> sans fragments dramatiques fabriqués, voir motifs 9 et 10— et son
> format de réécriture par défaut orienté vers tromper les
> détecteurs a été écarté, parce qu'ici humaniser c'est mieux expliquer, pas déguiser.

## Les règles de la maison

| Règle | Ce qu'elle signifie en pratique |
|---|---|
| Naturel, long quand il le faut | La longueur suit le sujet : complet là où il y a substance ou décision, court seulement là où l'affaire est vraiment courte. |
| Jamais télégraphique | Pas de fragments qui obligent à demander « qu'est-ce que c'est ? » ; l'explication complète est le produit. |
| Zéro invention | On ne cite que ce qui a été ouvert et lu ; ce qui n'est pas vérifié est marqué [à vérifier]. |
| Preuves étiquetées | Expérience de l'auteur, littérature citée, pratique commune ou en attente : chaque affirmation dit sa force. |
| Doses exactes | Quantité, unité, dilution ou surface, moment, fréquence et compatibilités. Sans dose, pas de recommandation. |
| Fiches de terrain | Quand oui, quand non, comment ça se prépare, à quoi s'attendre et quelles précautions garder. |
| APA 7 | Références réelles, titres recoupés, DOI qui se résolvent, rétractations déclarées. |
| Sans marques si la commande le demande | Principe actif et type de produit ; la marque seulement quand la commande porte sur elle. |
| Producteur ≠ vérificateur | Qui produit ne s'approuve pas ; une autre personne ou un agent vérifie contre la source et laisse un avis. |

## Ce qu'apporte ce dépôt

- **[SKILL.md](SKILL.md)** — la compétence complète, prête à utiliser avec un
  agent ou comme guide de rédaction humaine : principes, voix, fiches de
  terrain, citations APA 7 et flux de travail.
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** — le
  catalogue des motifs que cette maison évite, chacun avec sa correction.
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  les modèles fixes de la maison (fiche de terrain, avis de
  vérification et correction d'une erreur) sous les règles de fer : sans
  preuve pas de terminé, si on ne sait pas on consulte avant d'inventer,
  l'erreur s'admet d'abord, ce qui est corrigé ne se répète pas et jamais de secrets
  dans les fichiers.
- **[referencias/checklist.md](referencias/checklist.md)** — la liste de
  vérification avant publication, avec les points qui arrêtent la sortie.
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — le même
  contenu en modèle et en voix de la maison, avec le pourquoi de chaque changement.
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** — un
  détecteur Python en bibliothèque standard seulement qui signale phrases
  télégraphiques, béquilles, listes entassées, rythme uniforme global et
  par paragraphe, tirets enchaînés comme connecteur (sans toucher le trait d'union de
  plage de « 18–24 °C » ni les tirets de dialogue avec leur didascalie) et excès de format, avec ligne et correction
  suggérée. Avec `--original`, il compare la réécriture au brouillon
  et signale chiffres perdus, chiffres nouveaux sans appui et marques
  [à vérifier] effacées en humanisant. Il n'envoie le texte à aucun
  service et fonctionne hors ligne.
- **[tests/](tests/)** — les tests du détecteur, exécutables avec
  `python -m unittest discover -s tests -v` sans rien installer.

## Comment ça s'utilise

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

Le détecteur s'utilise ainsi, sur un fichier ou depuis l'entrée standard :

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

Son score ne dit pas si un texte « est de l'IA » : il dit où il sonne comme un modèle,
pour qu'un éditeur le réécrive avec jugement.

## Vérification : qui produit ne s'approuve pas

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

## Paternité et licence

Auteur : **Lucas Mateo Tabares Franco**, ingénieur agronome et auteur
éditorial. Cette méthode est le design propre de sa maison éditoriale : elle ne copie ni
code ni textes d'autres humaniseurs, et se publie sous licence
[MIT](LICENSE) pour que quiconque l'utilise, l'adapte et la partage
en citant la paternité.

Si tu l'appliques à un de tes textes et qu'elle te sert, la meilleure rétribution est celle que
cette maison pratique : publie aussi ta méthode, avec des preuves et sans
télégrammes.

---

*Clôture (révision 2026-12-13) : actif et maintenu par la maison. Usage : suivre Comment ça s'utilise ; il signale des motifs de style, il ne dicte pas un verdict définitif de paternité. Aucune clé, aucun jeton ni donnée privée dans ce README ; les secrets vivent hors du dépôt, dans le coffre sécurisé. Auteur : Lucas Mateo Tabares Franco.*

## Crédit d'origine

Merci à **blader** et aux contributeurs de [Humanizer](https://github.com/blader/humanizer), dont on a récolté des idées compatibles intégrées avec du code et des textes propres. Consulte la licence du projet d'origine dans son dépôt ; ce companion se publie sous MIT sans copier son code.

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. Si vous le trouvez utile et souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas requis pour l'utiliser, n'achète ni fonctionnalités ni support, et ne change pas la licence.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; un envoi sur un autre réseau peut entraîner la perte des fonds.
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
