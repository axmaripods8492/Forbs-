# 🎮 Rainline · 3D Games

[← Каталог](../README.md) · [English](../EN.md#3d-games) · [Русский](../RU.md#3d-games) · [Português](../PT-BR.md#3d-games) · [Español](../ES-AR.md#3d-games)

Выбери механику и открой её SKILL.md. Передай ассистенту исходники, движок и его версию, целевое устройство и желаемое управление. Попроси показать изменения и результаты проверки отдельно.

| Механика | Задача |
|---|---|
| [three-scene](../dist/rainline-three-scene/SKILL.md) | Создай адаптивную 3D-арену на Three.js |
| [player-motion](../dist/rainline-player-motion/SKILL.md) | Сделай движение героя относительно камеры |
| [follow-camera](../dist/rainline-follow-camera/SKILL.md) | Настрой камеру от третьего лица без прохода сквозь стены |
| [physics-step](../dist/rainline-physics-step/SKILL.md) | Отдели физику от частоты кадров |
| [wrestling](../dist/rainline-wrestling/SKILL.md) | Сделай проход в ноги в вольной борьбе |
| [combat-timing](../dist/rainline-combat-timing/SKILL.md) | Настрой удары и блок в спортивной игре |
| [car-drift](../dist/rainline-car-drift/SKILL.md) | Настрой аркадный дрифт на закрытой трассе |
| [npc-navigation](../dist/rainline-npc-navigation/SKILL.md) | Проложи путь NPC в обход препятствий |
| [character-animation](../dist/rainline-character-animation/SKILL.md) | Смешай анимации покоя, шага и бега |
| [gltf-assets](../dist/rainline-gltf-assets/SKILL.md) | Импортируй и оптимизируй героя GLB |
| [touch-controls](../dist/rainline-touch-controls/SKILL.md) | Добавь джойстик и кнопки действий на телефон |
| [mobile-performance](../dist/rainline-mobile-performance/SKILL.md) | Найди причины падения FPS на мобильном 3D-уровне |

## 🤼 Прототип борьбы

> Собери тренировку на круглом ковре. Управление слева, кнопки прохода и защиты справа. Покажи, как меняются стойка, захват и завершение. При защите разорви захват без начисления очков. Проверь повторный старт раунда.

Начни с двух простых тел и меток контакта. Подключай модели после проверки дистанции и переходов. Правила начисления очков в примере условные.

## 🚗 Тестовая трасса

> На плоском кольце выведи боковую скорость и угол поворота. Запиши два одинаковых поворота с ручником и без него. Покажи, за сколько секунд машина возвращает сцепление.

## 🧪 JavaScript

Из этой папки запусти `node --test motion.test.mjs`. Модуль [motion.mjs](motion.mjs) содержит расчёты для стика, сцепления и однократного контакта. Это изолированные примеры без графики. Для визуальных проверок потребуется движок и сцена.

Для изменения алгоритмов отредактируй [steps.json](steps.json), затем запусти `python3 ../build.py`.
