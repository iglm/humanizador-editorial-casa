<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center">
  <img src="assets/hero.svg" alt="Humanizador Editorial Casa: писать как человек, проверять как редактор" width="100%">
</p>

<p align="center">
  <img alt="Лицензия MIT" src="https://img.shields.io/badge/licencia-MIT-1d5c3a">
  <img alt="Python 3.10 или выше, только стандартная библиотека" src="https://img.shields.io/badge/python-3.10%2B%20stdlib-3776ab">
  <img alt="Редакционный и агрономический испанский" src="https://img.shields.io/badge/espa%C3%B1ol-editorial%20y%20agron%C3%B3mico-7a4b16">
  <img alt="Цитаты APA 7" src="https://img.shields.io/badge/citas-APA%207-14532d">
  <a href="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml"><img alt="Тесты" src="https://github.com/iglm/humanizador-editorial-casa/actions/workflows/tests.yml/badge.svg"></a>
</p>

# Humanizador Editorial Casa

**Собственный метод редакционного дома Lucas Mateo Tabares Franco** для
письма по-испански так, как пишет экспертный человек: естественно, полно,
с помеченными доказательствами, точными дозами и нулём выдумки. Он служит
книгам, статьям, полевым карточкам, сценариям и любому агрономическому или
редакционному тексту, который должен пониматься с первого раза и проверяться потом.

Очеловечивать в этом доме — не маскировать текст и не обманывать детекторы. Это
противоположность: убрать шаблонный наполнитель, объяснить связи, которые
скрывает телеграмма, и оставить каждое утверждение подкреплённым или помеченным
**[требуется проверка]**, чтобы читатель решал с информацией, а не с
прилагательными.

> Обновление 2026-12-13 (M-126): форк `iglm/humanizer` синхронизирован с
> Humanizer 5.0.0. Из апстрима интегрировано только совместимое с этим
> домом —редактирование по голосу и смыслу без цели по словам и простой
> язык без изготовленных драматических фрагментов, см. паттерны 9 и 10— и
> отброшен его формат переписывания по умолчанию, направленный на обман
> детекторов, потому что здесь очеловечивать — значит объяснять лучше, а не маскировать.

## Правила дома

| Правило | Что оно значит на практике |
|---|---|
| Естественно, длинно, когда требуется | Длина следует за темой: полно там, где есть содержание или решение, коротко только там, где дело действительно короткое. |
| Никогда не телеграфно | Никаких фрагментов, заставляющих спрашивать «что это?»; полное объяснение — это продукт. |
| Ноль выдумки | Цитируется только открытое и прочитанное; непроверенное помечается [требуется проверка]. |
| Помеченные доказательства | Опыт автора, цитируемая литература, обычная практика или ожидание: каждое утверждение называет свою силу. |
| Точные дозы | Количество, единица, разведение или площадь, момент, частота и совместимости. Нет дозы — нет рекомендации. |
| Полевые карточки | Когда да, когда нет, как готовится, чего ожидать и какие меры предосторожности соблюдать. |
| APA 7 | Настоящие ссылки, сверенные названия, разрешающиеся DOI, объявленные отзывы. |
| Без брендов, если задание просит | Действующее вещество и тип продукта; бренд только когда задание о нём. |
| Производитель ≠ проверяющий | Кто производит, не одобряет себя; другой человек или агент проверяет по источнику и оставляет вердикт. |

## Что приносит этот репозиторий

- **[SKILL.md](SKILL.md)** — полный навык, готовый к использованию с
  агентом или как руководство по человеческому письму: принципы, голос, полевые
  карточки, цитаты APA 7 и рабочий процесс.
- **[referencias/patrones-robot.md](referencias/patrones-robot.md)** —
  каталог паттернов, которых избегает этот дом, каждый со своим исправлением.
- **[referencias/plantillas-fijas.md](referencias/plantillas-fijas.md)** —
  фиксированные шаблоны дома (полевая карточка, вердикт
  проверки и исправление ошибки) под железными правилами: без
  доказательства нет завершённого, если не знаешь — консультируйся, прежде чем выдумывать,
  ошибка признаётся первой, исправленное не повторяется и никогда секретов
  в файлах.
- **[referencias/checklist.md](referencias/checklist.md)** — чек-лист
  перед публикацией, с пунктами, которые останавливают выход.
- **[ejemplos/antes-despues.md](ejemplos/antes-despues.md)** — то же
  содержание в шаблоне и в голосе дома, с причиной каждого изменения.
- **[scripts/detectar_patrones.py](scripts/detectar_patrones.py)** —
  детектор на Python только со стандартной библиотекой, который отмечает телеграфные фразы,
  слова-паразиты, нагромождённые списки, равномерный ритм в целом и
  по абзацам, сцепленные тире как соединитель (не трогая дефис
  диапазона «18–24 °C» и диалоговые тире с их ремаркой) и избытки формата, со строкой и предложенным
  исправлением. С `--original` он сравнивает переписанное с черновиком
  и отмечает потерянные цифры, новые цифры без подкрепления и стёртые при очеловечивании
  метки [требуется проверка]. Он не отправляет текст ни в какой
  сервис и работает офлайн.
- **[tests/](tests/)** — тесты детектора, запускаемые
  `python -m unittest discover -s tests -v` без установки чего-либо.

## Как используется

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

Детектор используется так, по файлу или со стандартного ввода:

```bash
python scripts/detectar_patrones.py borrador.md
cat borrador.md | python scripts/detectar_patrones.py - --json
python scripts/detectar_patrones.py borrador.md --umbral 40   # código 1 si supera el umbral, útil en CI
python scripts/detectar_patrones.py reescrito.md --original borrador.md  # preservar cifras y evidencia
```

Его балл не говорит, «ИИ ли» текст: он говорит, где тот звучит как шаблон,
чтобы редактор переписал его с суждением.

## Проверка: кто производит, не одобряет себя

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

## Публикация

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

## Авторство и лицензия

Автор: **Lucas Mateo Tabares Franco**, инженер-агроном и редакционный
автор. Этот метод — собственный дизайн его редакционного дома: он не копирует
код или тексты других очеловечивателей и публикуется под лицензией
[MIT](LICENSE), чтобы любой мог использовать, адаптировать и делиться им,
цитируя авторство.

Если ты применишь его к своему тексту и он тебе послужит, лучшая отдача — та, которую
практикует этот дом: опубликуй и свой метод, с доказательствами и без
телеграмм.

---

*Закрытие (проверка 2026-12-13): активен и поддерживается домом. Использование: следовать «Как используется»; он отмечает паттерны стиля, не диктует окончательный вердикт авторства. Никаких ключей, токенов и приватных данных в этом README; секреты живут вне репозитория, в безопасном хранилище. Автор: Lucas Mateo Tabares Franco.*

## Указание источника

Спасибо **blader** и участникам [Humanizer](https://github.com/blader/humanizer), из которого были собраны совместимые идеи и интегрированы с собственным кодом и текстами. Проверь лицензию исходного проекта в его репозитории; этот компаньон публикуется под MIT без копирования его кода.

<!-- donaciones-lucas-mateo -->
## Поддержать этот проект

Этот проект бесплатен и имеет открытый исходный код по своей лицензии и останется таким. Если он полезен вам и вы хотите поддержать работу Lucas Mateo Tabares Franco, вы можете сделать добровольное пожертвование. Пожертвование не требуется для использования, не покупает функции или поддержку и не меняет лицензию.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Пожертвование криптовалютой</summary>

- **USDT (сеть BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (сеть Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (сеть Tron / TRC20; минимальный депозит >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Используйте только сеть, указанную для каждого актива; отправка по другой сети может привести к потере средств.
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
