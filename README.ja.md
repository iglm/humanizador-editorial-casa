<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa：人のように書き、編集者のように検証する" width="100%">
</p>

<p align="center">
  <img alt="MIT ライセンス" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 以上、標準ライブラリのみ" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="編集と農学のスペイン語" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="APA 7 引用" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="テスト" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**Lucas Mateo Tabares Franco の編集の家の自有の方法**で、
専門家が書くようにスペイン語で書くためのものです：自然で、完全で、
証拠にラベルがあり、用量が正確で、捏造ゼロ。本、
記事、フィールドシート、台本、そして一度で理解でき
後で検証できるあらゆる農学・編集テキストに役立ちます。

この家で人間らしくするとは、テキストを偽装したり検出器を欺いたりすることではありません。
反対です：テンプレートの詰め物を取り除き、電報式の文字が隠す
つながりを説明し、すべての主張に根拠を持たせるか
**[要検証]** と印を付け、読者が形容詞ではなく情報で判断できるようにします。

> 更新 2026-12-13（M-126）：フォーク `iglm/humanizer` を
> Humanizer 5.0.0 に同期。上流からはこの家と互換性のあるものだけを
> 統合しました——字数目標なしに声と意味で編集すること、製造された
> 劇的断片のない平易な言語、パターン 9 と 10 を参照——そして
> 検出器を欺くためのデフォルトの書き換え形式は捨てました。
> ここで人間らしくするとは、よりよく説明することであって、偽装ではないからです。

## 家のルール

| ルール | 実践で何を意味するか |
|---|---|
| 自然に、必要なときは長く | 長さはテーマに従います：実質や判断があるところでは完全、事柄が本当に短いところでのみ短く。 |
| 決して電報式にしない | 「それは何？」と聞かざるを得ない断片はなし。完全な説明が製品です。 |
| 捏造ゼロ | 開いて読んだものだけを引用します。未確認のものは [要検証] と印を付けます。 |
| ラベル付き証拠 | 著者の経験、引用文献、一般的実践、または保留中：すべての主張がその強さを示します。 |
| 正確な用量 | 量、単位、希釈または面積、時期、頻度、適合性。用量がなければ推奨もありません。 |
| フィールドシート | いつ可か、いつ不可か、どう調製するか、何が期待できるか、どんな予防策を守るか。 |
| APA 7 | 本物の参考文献、照合済みのタイトル、解決する DOI、宣言された撤回。 |
| 依頼が求めればブランドなし | 有効成分と製品タイプ。ブランドは依頼がそれについての場合のみ。 |
| 制作者 ≠ 検証者 | 制作者は自分を承認しません。別の人やエージェントが出典と照合して判定を残します。 |

## このリポジトリがもたらすもの

- **[SKILL.md](SKILL.md)** — 完全なスキル。エージェントと一緒に使うにも、
  人間の執筆ガイドとしても使えます：原則、声、フィールド
  シート、APA 7 引用、ワークフロー。
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** — この家が
  避けるパターンのカタログ。各パターンに修正方法付き。
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  家の固定テンプレート（フィールドシート、検証
  判定、誤りの訂正）。鉄のルールの下にあります：証拠がなければ
  完了はなし、知らなければ捏造の前に相談する、
  誤りはまず認める、訂正したことは繰り返さない、ファイルに秘密は決して入れない。
- **[referencias/checklist.md](referencias/checklist.md)** — 公開前の
  チェックリスト。公開を止める項目付き。
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — 同じ
  内容のテンプレート版と家の声版。各変更の理由付き。
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** —
  標準ライブラリのみの Python 検出器。電報式の文、
  口癖、積み重なったリスト、全体と段落ごとの均一なリズム、
  接続詞としての連なったダッシュ（「18–24 °C」の範囲
  ハイフンや、ト書き付きの対話ダッシュには触れません）、書式の過剰を、
  行と推奨修正とともに指摘します。`--original` では書き換えを草稿と比べ、
  失われた数字、根拠のない新しい数字、人間らしくする際に消された
  [要検証] の印を指摘します。テキストをどのサービスにも送らず、
  オフラインで動きます。
- **[tests/](tests/)** — 検出器のテスト。
  `python -m unittest discover -s tests -v` で、何もインストールせずに実行できます。

## 使い方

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

検出器はこのように、ファイルに対して、または標準入力から使います：

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

そのスコアはテキストが「AI かどうか」を言いません。どこがテンプレートのように聞こえるかを示し、
編集者が判断を持って書き直せるようにします。

## 検証：制作者は自分を承認しない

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

## 公開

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

## 著作者性とライセンス

著者：**Lucas Mateo Tabares Franco**、農学技師で編集
著者。この方法は彼の編集の家の自有の設計です。他の人間化ツールの
コードもテキストもコピーせず、[MIT](LICENSE) ライセンスで公開され、
誰でも著作者性を引用して使い、適応し、共有できます。

自分のテキストに適用して役に立ったら、最良の返礼はこの家が
実践するものです：あなたの方法も、証拠とともに、電報式なしに公開してください。

---

*締め（2026-12-13 レビュー）：アクティブで、家が保守しています。使い方：「使い方」に従うこと。スタイルのパターンを指摘し、最終的な著作者性の判定は下しません。この README にキー、トークン、私的データはありません。秘密はリポジトリの外、安全な保管庫にあります。著者：Lucas Mateo Tabares Franco。*

## 出典クレジット

**blader** と [Humanizer](https://github.com/blader/humanizer) の貢献者に感謝します。そこから互換性のあるアイデアを収穫し、自有のコードとテキストで統合しました。源プロジェクトのライセンスはそのリポジトリで確認してください。このコンパニオンはそのコードをコピーせず MIT で公開されています。

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトはそのライセンスの下で無料かつオープンソースであり、今後もそうあり続けます。役に立つと感じ、Lucas Mateo Tabares Franco の仕事を支援したい場合は、任意で寄付できます。寄付は使用の要件ではなく、機能やサポートを購入するものでもなく、ライセンスを変更するものでもありません。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>暗号資産による寄付</summary>

- **USDT（BEP20 / BNB Smart Chain ネットワーク）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin ネットワーク）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 ネットワーク；最低入金 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各資産に示されたネットワークのみを使用してください。別のネットワークで送ると資金を失う可能性があります。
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
