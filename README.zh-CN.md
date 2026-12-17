<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa：像人一样写，像编辑一样验证" width="100%">
</p>

<p align="center">
  <img alt="MIT 许可证" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 或更高版本，仅标准库" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="编辑与农学西班牙语" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="APA 7 引用" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="测试" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**Lucas Mateo Tabares Franco 编辑之家的自有方法**，用于
像专家一样用西班牙语写作：自然、完整、
证据有标签、剂量精确、零杜撰。它适用于
书籍、文章、田间卡、脚本，以及任何必须一次读懂、
之后又能验证的农学或编辑文本。

在本之家，人性化不是伪装文本或欺骗检测器。恰恰
相反：去掉模板填充，解释电报式文字隐藏的
联系，并让每个论断都有依据或标为
**[待验证]**，使读者凭信息而不是形容词做决定。

> 更新 2026-12-13（M-126）：分支 `iglm/humanizer` 已同步到
> Humanizer 5.0.0。只整合了与本之家兼容的上游内容
> ——按声音和意义编辑、不设字数目标、使用平实
> 语言且没有制造的戏剧性碎片，见模式 9 和 10——并
> 弃用了其旨在欺骗检测器的默认改写格式，
> 因为这里的人性化是解释得更好，而不是伪装。

## 本之家的规则

| 规则 | 实践中意味着什么 |
|---|---|
| 自然，需要时长 | 篇幅跟随主题：有实质或决策之处完整，只有事情真的短时才短。 |
| 永不电报式 | 没有迫使人问「那是什么？」的碎片；完整的解释就是产品。 |
| 零杜撰 | 只引用打开并读过的内容；未核查的标为 [待验证]。 |
| 证据有标签 | 作者经验、引用的文献、常见做法或待定：每个论断都说明其强度。 |
| 剂量精确 | 数量、单位、稀释或面积、时机、频率和相容性。没有剂量就没有建议。 |
| 田间卡 | 何时可以、何时不可以、如何配制、预期什么、要保留什么预防措施。 |
| APA 7 | 真实参考文献、核对过的标题、能解析的 DOI、声明的撤稿。 |
| 任务要求时不用品牌 | 活性成分和产品类型；只有任务是关于品牌时才用品牌。 |
| 制作者 ≠ 验证者 | 制作者不批准自己；另一个人或智能体对照来源验证并留下裁定。 |

## 本仓库带来什么

- **[SKILL.md](SKILL.md)** — 完整的技能，可与智能体一起使用，
  也可作为人类写作指南：原则、声音、田间
  卡、APA 7 引用和工作流程。
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** — 本之家
  避免的模式目录，每个模式都有其修正方法。
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  本之家的固定模板（田间卡、验证
  裁定和错误更正），遵循铁律：没有
  证明就没有完成，不知道就先咨询再杜撰，
  先承认错误，已更正的不重复，文件中永不放秘密。
- **[referencias/checklist.md](referencias/checklist.md)** — 发布前
  检查清单，包含会阻止发布的要点。
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — 同一
  内容的模板版和本之家声音版，并说明每处改变的原因。
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** — 一个
  仅用标准库的 Python 检测器，指出电报式短语、
  口头禅、堆积的列表、整体和每段的均匀节奏、
  作为连接词的连环破折号（不触碰「18–24 °C」的范围
  连字符，也不触碰带舞台指示的对话破折号）以及格式过度，并给出
  行号和建议修正。用 `--original` 时，它把改写与草稿比较，
  指出丢失的数字、没有依据的新数字，以及人性化时被抹去的
  [待验证] 标记。它不把文本发送到任何
  服务，且可离线运行。
- **[tests/](tests/)** — 检测器的测试，可用
  `python -m unittest discover -s tests -v` 运行，无需安装任何东西。

## 如何使用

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

检测器这样使用，针对文件或从标准输入：

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

它的分数不说明文本「是不是 AI」：它说明哪里听起来像模板，
以便编辑凭判断重写它。

## 验证：制作者不批准自己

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

## 发布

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

## 作者身份与许可证

作者：**Lucas Mateo Tabares Franco**，农艺工程师和编辑
作者。本方法是其编辑之家的自有设计：不复制其他人性化工具的
代码或文本，并以 [MIT](LICENSE) 许可证发布，
使任何人都能使用、改编和分享它，
并注明作者身份。

如果你把它用在自己的文本上且对你有用，最好的回报是本之家
践行的那种：也发布你的方法，带证据、不用
电报式文字。

---

*结尾（2026-12-13 审查）：活跃并由本之家维护。使用方法：遵循「如何使用」；它指出风格模式，不裁定最终的作者身份。本 README 中没有密钥、令牌或私人数据；秘密存放在仓库之外的安全保管库中。作者：Lucas Mateo Tabares Franco。*

## 来源致谢

感谢 **blader** 和 [Humanizer](https://github.com/blader/humanizer) 的贡献者，我们从中收获了兼容的想法，并用自有代码和文本加以整合。请在其仓库中查看源项目的许可证；本配套项目以 MIT 发布，不复制其代码。

<!-- donaciones-lucas-mateo -->
## 支持这个项目

本项目在其许可证下免费且开源，并将一直如此。如果你觉得它有用，并想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用它的必要条件，不会购买功能或支持，也不会改变许可证。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请仅使用每个资产所示的网络；通过其他网络发送可能导致资金损失。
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
