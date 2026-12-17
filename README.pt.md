<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa: escrever como pessoa, verificar como editor" width="100%">
</p>

<p align="center">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 ou superior, só biblioteca padrão" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="Espanhol editorial e agronômico" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="Citações APA 7" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="Testes" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**Método próprio da casa editorial de Lucas Mateo Tabares Franco** para
escrever em espanhol como escreve uma pessoa especialista: natural, completo,
com a evidência etiquetada, as doses exatas e zero invenção. Serve para
livros, artigos, fichas de campo, roteiros e qualquer texto agronômico ou
editorial que deva ser entendido de primeira e poder ser verificado depois.

Humanizar, nesta casa, não é disfarçar um texto nem enganar detectores. É
o contrário: tirar o enchimento de modelo, explicar as conexões que
o telegrama esconde e deixar cada afirmação respaldada ou marcada
**[por verificar]**, para que o leitor decida com informação e não com
adjetivos.

> Atualização 2026-12-13 (M-126): fork `iglm/humanizer` sincronizado com o
> Humanizer 5.0.0. Do upstream integrou-se só o compatível com esta
> casa —editar por voz e sentido sem meta de palavras e linguagem simples
> sem fragmentos dramáticos manufaturados, ver padrões 9 e 10— e
> descartou-se seu formato de reescrita padrão orientado a enganar
> detectores, porque aqui humanizar é explicar melhor, não disfarçar.

## As regras da casa

| Regra | O que significa na prática |
|---|---|
| Natural, longo quando requerer | A extensão segue o tema: completo onde há substância ou decisão, curto só onde o assunto é curto de verdade. |
| Nunca telegráfico | Nada de fragmentos que obriguem a perguntar «o que é isso?»; a explicação completa é o produto. |
| Zero invenção | Só se cita o aberto e lido; o não comprovado vai marcado [por verificar]. |
| Evidência etiquetada | Experiência do autor, literatura citada, prática comum ou pendente: cada afirmação diz sua força. |
| Doses exatas | Quantidade, unidade, diluição ou área, momento, frequência e compatibilidades. Sem dose não há recomendação. |
| Fichas de campo | Quando sim, quando não, como se prepara, o que esperar e que precauções guardar. |
| APA 7 | Referências reais, títulos conferidos, DOI que resolvem, retratações declaradas. |
| Sem marcas se o encargo pedir | Princípio ativo e tipo de produto; a marca só quando o encargo é sobre ela. |
| Produtor ≠ verificador | Quem produz não se aprova; outra pessoa ou agente verifica contra a fonte e deixa parecer. |

## O que traz este repositório

- **[SKILL.md](SKILL.md)** — a habilidade completa, pronta para usar com um
  agente ou como guia de redação humana: princípios, voz, fichas de
  campo, citações APA 7 e fluxo de trabalho.
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** — o
  catálogo de padrões que esta casa evita, cada um com seu conserto.
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  os modelos fixos da casa (ficha de campo, parecer de
  verificação e correção de um erro) sob as regras de ferro: sem
  prova não há concluído, se não se sabe consulta-se antes de inventar,
  o erro admite-se primeiro, o corrigido não se repete e jamais segredos
  em arquivos.
- **[referencias/checklist.md](referencias/checklist.md)** — a lista de
  verificação prévia a publicar, com os pontos que detêm a saída.
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — o mesmo
  conteúdo em modelo e em voz da casa, com o porquê de cada mudança.
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** — um
  detector em Python só de biblioteca padrão que aponta frases
  telegráficas, muletas, listas amontoadas, ritmo uniforme global e
  por parágrafo, travessões encadeados como conector (sem tocar o hífen de
  faixa de «18–24 °C» nem os travessões de diálogo com sua rubrica) e excessos de formato, com linha e conserto
  sugerido. Com `--original` compara a reescrita contra o rascunho
  e aponta cifras perdidas, cifras novas sem respaldo e marcas
  [por verificar] apagadas ao humanizar. Não envia o texto a nenhum
  serviço e roda sem conexão.
- **[tests/](tests/)** — os testes do detector, executáveis com
  `python -m unittest discover -s tests -v` sem instalar nada.

## Como se usa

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

O detector usa-se assim, sobre um arquivo ou desde a entrada padrão:

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

Sua pontuação não diz se um texto «é de IA»: diz onde soa a modelo,
para que uma pessoa editora o reescreva com critério.

## Verificação: quem produz não se aprova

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

## Publicação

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

## Autoria e licença

Autor: **Lucas Mateo Tabares Franco**, engenheiro agrônomo e autor
editorial. Este método é desenho próprio de sua casa editorial: não copia
código nem textos de outros humanizadores, e publica-se sob licença
[MIT](LICENSE) para que qualquer um o use, o adapte e o compartilhe
citando a autoria.

Se o aplicares a um texto teu e te servir, a melhor retribuição é a que
esta casa pratica: publica também teu método, com evidência e sem
telegramas.

---

*Fechamento (revisão 2026-12-13): ativo e em manutenção pela casa. Uso: seguir Como se usa; aponta padrões de estilo, não dita um veredito definitivo de autoria. Sem chaves, tokens nem dados privados neste README; os segredos vivem fora do repositório, no cofre seguro. Autor: Lucas Mateo Tabares Franco.*

## Crédito de origem

Obrigado a **blader** e aos contribuidores do [Humanizer](https://github.com/blader/humanizer), do qual se colheram ideias compatíveis integradas com código e textos próprios. Revisa a licença do projeto de origem em seu repositório; este companion publica-se sob MIT sem copiar seu código.

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é gratuito e de código aberto sob a sua licença, e continuará sendo. Se ele for útil para você e quiser apoiar o trabalho de Lucas Mateo Tabares Franco, pode fazer uma doação voluntária. Doar não é requisito para usá-lo, não compra recursos nem suporte, e não muda a licença.

- **Binance Pay ID (UID da Binance):** `73300140`

<details>
<summary>Doação com criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede indicada para cada ativo; enviar por outra rede pode causar a perda dos fundos.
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
