<div align="center">

# 🌧️ Rainline Skills

**Video · Design · Automation · Documents**

![Skills](https://img.shields.io/badge/Skills-80-635BFF?style=for-the-badge) ![Examples](https://img.shields.io/badge/Examples-320-007E87?style=for-the-badge) ![Languages](https://img.shields.io/badge/Languages-4-D14975?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3.9%2B-2563EB?style=for-the-badge) ![License](https://img.shields.io/badge/License-MIT-15803D?style=for-the-badge)

[English](EN.md) · [Русский](RU.md) · [Português do Brasil](PT-BR.md) · [Español de Argentina](ES-AR.md)

</div>

Independent, multilingual task guides for AI assistants. Pick a workflow, supply your own materials and check the result against a concrete target. Each language edition covers all 80 tasks.

**Rainline Skills** — каталог задач для ИИ-ассистентов. В каждой карточке есть три части. 📥 показывает, что подготовить, цитата даёт готовый запрос, а ✅ подсказывает, как проверить результат.

## 🎮 3D Game Development

[12 игровых навыков](games/README.md) · [Все 80 файлов SKILL.md](dist/) · [Примеры JavaScript](games/motion.mjs)

Начни с движения и камеры, затем подключи физику и сенсорное управление. Для спортивного прототипа выбери борьбу или тайминг ударов. Для автосимулятора попробуй модель бокового сцепления. Подробные алгоритмы и проверки игровых навыков написаны на английском, примеры запросов доступны на четырёх языках.

## 🧭 Каталог · Explore

| Раздел | Карточки | Что можно сделать |
| --- | ---: | --- |
| 🎮 [3D Games](games/README.md) | 12 | Three.js, анимация, борьба, управление, дрифт, NPC и оптимизация |
| 🟪 [HyperFrames](RU.md#hyperframes) | 5 | Анимировать заголовки, собрать HTML-заставку или превратить лендинг в видеодемо |
| 🟥 [Adobe](RU.md#adobe) | 18 | Обработать серию фотографий, очистить речь от шума, подготовить макеты для соцсетей |
| 🟦 [Workspace](RU.md#workspace) | 11 | Найти файлы, собрать шаблон брифа, разобрать комментарии команды |
| 🟩 [ChatGPT](RU.md#chatgpt) | 15 | Построить график, разобрать видео по таймкодам, подготовить тест по теме |
| 🟧 [Office](RU.md#office) | 4 | Проверить таблицу из PDF, оформить DOCX, подготовить слайды и бюджет XLSX |
| 🟨 [Remotion](RU.md#remotion) | 14 | Синхронизировать звук, добавить субтитры, проверить кадры и экспортировать MP4 |
| 🟫 [OpenAI](RU.md#openai) | 1 | Найти пример Responses API для своей версии SDK |

## 🎬 Пример проекта · Vertical video

Собери вертикальный ролик из своих клипов. Начни с [разбора видео](RU.md#48--video-understanding), затем выбери [композицию](RU.md#56--remotion-create) и [экспорт](RU.md#64--remotion-render). Для первого запроса достаточно приложить исходники и указать, какие моменты сохранить.

> Найди три самых чётких плана машины и укажи их таймкоды. Предложи монтаж на 15 секунд в формате 1080×1920, 60 fps. Начни с общего плана, затем покажи детали и закончи проездом. Сохрани звук двигателя. Перед экспортом покажи план склеек.

| Время | Кадры при 60 fps | Проверка |
| --- | --- | --- |
| 0–3 с | 0–179 | Машина целиком помещается в кадр |
| 3–9 с | 180–539 | Детали в фокусе, звук на склейках ровный |
| 9–15 с | 540–899 | Проезд завершается без чёрного кадра |

**Контроль экспорта** · 15 секунд × 60 кадров/с = 900 кадров. Если исходник снят при 30 fps, проверь движение покадрово. При экспорте в 60 fps кадры могут повторяться.

## ⚡ Быстрый старт · Quick start

1. Открой инструкцию на своём языке. Поиск по странице работает по названию навыка и тексту запроса.
2. Скопируй цитату, замени параметры на свои и приложи материалы в чате с доступом к нужному инструменту.
3. Проверь результат по строке ✅. Если нужна правка, укажи конкретную страницу, кадр или участок изображения.

> [!NOTE]
> Примеры можно использовать прямо из браузера. Python нужен только для создания отдельных файлов `SKILL.md`. Код сторонних сервисов, аккаунты и подписки в проект не входят.

## 🔎 Rainline CLI · Offline search and ZIP export

Search across four languages, display results in your preferred language and export only the guides you need. Python 3.9+ with the standard library is enough. No API key or network connection is needed after download.

```sh
python3 build.py search дрифт --lang ru
python3 build.py search wrestling --lang es-ar
python3 build.py pack sports.zip wrestling car-drift
python3 build.py check
```

Поиск работает по ID и тексту всех четырёх языков. Параметр `--lang` выбирает язык ответа. Первый запрос покажет `car-drift`. В архив попадут два каталога с инструкциями и лицензия MIT. Если файл уже существует, выбери другое имя. Команда `check` сверяет сгенерированные файлы с исходниками без перезаписи.

**Exit codes** · 0 success · 1 no matches or validation error (see stderr) · 2 invalid command syntax.

## 🛠️ Генератор · Python 3.9+

```bash
cd Rainline-Skills
python3 build.py
```

[build.py](build.py) читает [catalog.tsv](catalog.tsv). В каждой строке пять полей, разделённых табуляцией. Первое поле задаёт идентификатор, следующие четыре содержат примеры EN, RU, PT-BR и ES-AR. Число навыков определяется по каталогу. Каждый идентификатор должен быть уникальным.

После запуска открой, например, `dist/rainline-remotion-render/SKILL.md`. Генератор включает общий порядок работы и примеры из TSV. Дополнительные подсказки для проверки хранятся в языковых руководствах. При повторном запуске файлы в папках навыков перезаписываются.

## 🌍 Contributing · Как помочь

Чтобы предложить исправление, укажи язык, номер карточки, текущую фразу и свой вариант. Если меняешь пример запроса, обнови его в соответствующем руководстве и TSV. Проверь сборку перед отправкой. Используй вымышленные данные вместо личных файлов и ключей доступа.

## Build / Сборка / Gerar / Generar

From this directory run `python3 build.py`. Each generated folder in `dist/` contains a SKILL.md for review and manual import into a compatible client. No dependencies or network calls. Rebuilding replaces generated files. Edit [catalog.tsv](catalog.tsv) to change examples in EN, RU, PT-BR and ES-AR order.

В папке проекта запусти `python3 build.py`. Папки с инструкциями появятся в `dist/`. Выбери нужные и импортируй их в совместимый клиент. Изменения вноси в catalog.tsv до повторной сборки.

Na pasta do projeto, execute `python3 build.py`. Revise as pastas em `dist/` e importe as necessárias em um cliente compatível.

Desde la carpeta del proyecto, ejecutá `python3 build.py`. Revisá las carpetas en `dist/` e importá las que necesites en un cliente compatible.

## Scope

Independent prompt templates. No vendor implementation, credentials, plug-in installation or account permissions are included. MIT applies to the original material here only. Service names identify the intended tools. No endorsement is implied.


[MIT License](LICENSE)
