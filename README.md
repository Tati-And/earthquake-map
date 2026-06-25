# 🌍 Earthquake Map

> **[English](#english) | [Русский](#русский)**

---

## English

An interactive desktop application that fetches live earthquake data from the USGS API and visualizes it on a world map.

### Features

- Live data from the [USGS Earthquake Hazards Program](https://earthquake.usgs.gov/)
- Filter by time period: **Day / Week / Month**
- Filter by minimum magnitude: **1.0 / 2.5 / 4.5**
- Interactive HTML map opens in your browser (zoom, click, hover)
- Point size and color reflect earthquake magnitude
- Clean GUI built with CustomTkinter (light/dark theme support)

### Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core language |
| CustomTkinter | Desktop GUI |
| Plotly | Interactive map visualization |
| USGS GeoJSON API | Live earthquake data |
| urllib / json | HTTP requests and data parsing |

### Installation

```bash
git clone https://github.com/Tati-And/earthquake-map.git
cd earthquake-map
pip install -r requirements.txt
python earthquake_map.py
```

### How It Works

1. Select a time period and minimum magnitude in the GUI
2. Click **Build map**
3. The app downloads the latest data from USGS
4. An interactive map opens in your default browser

### Screenshot

![Main window](screenshot.png)
 
---

## Русский

Десктопное приложение для визуализации землетрясений в реальном времени на основе данных USGS.

### Возможности

- Живые данные от [USGS Earthquake Hazards Program](https://earthquake.usgs.gov/)
- Фильтрация по периоду: **день / неделя / месяц**
- Фильтрация по минимальной магнитуде: **1.0 / 2.5 / 4.5**
- Интерактивная HTML-карта открывается в браузере (зум, клик, наведение)
- Размер и цвет точки отражают магнитуду землетрясения
- Интерфейс на CustomTkinter с поддержкой светлой и тёмной темы

### Стек технологий

| Инструмент | Назначение |
|---|---|
| Python 3.10+ | Основной язык |
| CustomTkinter | Десктопный GUI |
| Plotly | Интерактивная визуализация карты |
| USGS GeoJSON API | Данные о землетрясениях |
| urllib / json | HTTP-запросы и разбор данных |

### Установка

```bash
git clone https://github.com/Tati-And/earthquake-map.git
cd earthquake-map
pip install -r requirements.txt
python earthquake_map.py
```

### Как это работает

1. Выбери период и минимальную магнитуду в интерфейсе
2. Нажми **Build map**
3. Приложение скачает актуальные данные USGS
4. Интерактивная карта откроется в браузере

---

### Скриншот

![Главное окно приложения](screenshot.png)

---
*Data provided by the U.S. Geological Survey (USGS)*
