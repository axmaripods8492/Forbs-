<div align="center">

# 🌧️ Rainline Skills

**Video · Design · Automation · Documents**

![Skills](https://img.shields.io/badge/Skills-80-635BFF?style=for-the-badge) ![Examples](https://img.shields.io/badge/Examples-320-007E87?style=for-the-badge) ![Languages](https://img.shields.io/badge/Languages-4-D14975?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3.9%2B-2563EB?style=for-the-badge) ![License](https://img.shields.io/badge/License-MIT-15803D?style=for-the-badge)

[English](Rainline-Skills/EN.md) · [Русский](Rainline-Skills/RU.md) · [Português do Brasil](Rainline-Skills/PT-BR.md) · [Español de Argentina](Rainline-Skills/ES-AR.md)

</div>

Independent, multilingual task guides for AI assistants. Pick a workflow, supply your own materials and check the result against a concrete target. Each language edition covers all 80 tasks.

**Rainline Skills** — каталог задач для ИИ-ассистентов. В каждой карточке есть три части. 📥 показывает, что подготовить, цитата даёт готовый запрос, а ✅ подсказывает, как проверить результат.

## 🔎 Rainline CLI · Offline search and ZIP export

Search across four languages, display results in your preferred language and export only the guides you need. Python 3.9+ with the standard library is enough. No API key or network connection is needed after download.

```sh
git clone https://github.com/axmaripods8492/Forbs-.git
cd Forbs-/Rainline-Skills
python3 build.py search дрифт --lang ru
python3 build.py search wrestling --lang es-ar
python3 build.py pack sports.zip wrestling car-drift
python3 build.py check
```

Поиск работает по ID и тексту всех четырёх языков. Параметр `--lang` выбирает язык ответа. Первый запрос покажет `car-drift`. В архив попадут два каталога с инструкциями и лицензия MIT. Если файл уже существует, выбери другое имя. Команда `check` сверяет сгенерированные файлы с исходниками без перезаписи.

**Exit codes** · 0 success · 1 no matches or validation error (see stderr) · 2 invalid command syntax.

[Contributing](CONTRIBUTING.md) · [License](LICENSE) · [Python tests](Rainline-Skills/test_build.py)

## 🎮 3D Game Development

[12 игровых навыков](Rainline-Skills/games/README.md) · [Все 80 файлов SKILL.md](Rainline-Skills/dist/) · [Примеры JavaScript](Rainline-Skills/games/motion.mjs)

Начни с движения и камеры, затем подключи физику и сенсорное управление. Для спортивного прототипа выбери борьбу или тайминг ударов. Для автосимулятора попробуй модель бокового сцепления. Подробные алгоритмы и проверки игровых навыков написаны на английском, примеры запросов доступны на четырёх языках.

## 🧭 Каталог · Explore

| Раздел | Карточки | Что можно сделать |
| --- | ---: | --- |
| 🎮 [3D Games](Rainline-Skills/games/README.md) | 12 | Three.js, анимация, борьба, управление, дрифт, NPC и оптимизация |
| 🟪 [HyperFrames](Rainline-Skills/RU.md#hyperframes) | 5 | Анимировать заголовки, собрать HTML-заставку или превратить лендинг в видеодемо |
| 🟥 [Adobe](Rainline-Skills/RU.md#adobe) | 18 | Обработать серию фотографий, очистить речь от шума, подготовить макеты для соцсетей |
| 🟦 [Workspace](Rainline-Skills/RU.md#workspace) | 11 | Найти файлы, собрать шаблон брифа, разобрать комментарии команды |
| 🟩 [ChatGPT](Rainline-Skills/RU.md#chatgpt) | 15 | Построить график, разобрать видео по таймкодам, подготовить тест по теме |
| 🟧 [Office](Rainline-Skills/RU.md#office) | 4 | Проверить таблицу из PDF, оформить DOCX, подготовить слайды и бюджет XLSX |
| 🟨 [Remotion](Rainline-Skills/RU.md#remotion) | 14 | Синхронизировать звук, добавить субтитры, проверить кадры и экспортировать MP4 |
| 🟫 [OpenAI](Rainline-Skills/RU.md#openai) | 1 | Найти пример Responses API для своей версии SDK |

## 🎬 Пример проекта · Vertical video

Собери вертикальный ролик из своих клипов. Начни с [разбора видео](Rainline-Skills/RU.md#48--video-understanding), затем выбери [композицию](Rainline-Skills/RU.md#56--remotion-create) и [экспорт](Rainline-Skills/RU.md#64--remotion-render). Для первого запроса достаточно приложить исходники и указать, какие моменты сохранить.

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

## 📦 Project files

[Руководство по сборке · Build guide](Rainline-Skills/README.md) · [Python](Rainline-Skills/build.py) · [TSV](Rainline-Skills/catalog.tsv) · [MIT](Rainline-Skills/LICENSE)

Run `python3 Rainline-Skills/build.py` from the repository root to generate 80 local guide folders. Import only the ones you need into a compatible client. Third-party services require separate access.
