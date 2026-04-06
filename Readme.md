# 🌍 Geospatial Data and Urban Sustainability Analysis — Nairobi

## 📌 Project Overview

This project analyzes **urban sustainability and population distribution in Nairobi, Kenya** using real-world geospatial and climate datasets. It combines **satellite-based population data, OpenStreetMap features, and climate data** to understand spatial inequality and environmental patterns in a rapidly growing city.

---

## 🎯 Objectives

* Analyze **population density distribution** across Nairobi
* Identify **high-density urban clusters**
* Study **climate trends** as a proxy for environmental conditions
* Explore relationships between **urbanization and sustainability**

---

## 📊 Datasets Used

### 🌍 1. WorldPop Population Data

* **Source:** WorldPop
* **Resolution:** 100m × 100m grid
* **Type:** GeoTIFF raster
* **Link:** https://data.worldpop.org/GIS/Population/Global_2000_2020_Constrained/2020/BSGM/KEN/ken_ppp_2020_UNadj_constrained.tif
* **License:** CC BY 4.0

---

### 🗺️ 2. OpenStreetMap (OSM)

* **Source:** OpenStreetMap via `osmnx`
* **Data:** Land use, parks, roads
* **Link:** https://www.openstreetmap.org
* **License:** ODbL

---

### 🌡️ 3. Climate Data (Open-Meteo API)

* **Source:** Open-Meteo
* **Data:** Daily temperature (2015–2023)
* **Link:** https://open-meteo.com/
* **License:** Free for research use

---

## ⚙️ Technologies Used

* Python
* GeoPandas
* Rasterio
* OSMnx
* Pandas & NumPy
* Matplotlib & Seaborn

---

## 🧠 Methodology

1. **Data Acquisition**

   * Downloaded population raster (WorldPop)
   * Fetched OSM data using `osmnx`
   * Retrieved climate data via API

2. **Geospatial Processing**

   * Clipped raster to Nairobi bounding box
   * Cleaned and transformed spatial data

3. **Analysis**

   * Computed population statistics
   * Analyzed distribution patterns
   * Evaluated climate trends

4. **Visualization**

   * Population density heatmap
   * Population distribution histogram
   * Climate trend line chart

---

## 📈 Results

### 🌍 Population Density Map

* Highlights **high-density clusters** in central and informal settlements
* Reveals strong **spatial inequality**

### 📊 Population Distribution

* Highly **right-skewed distribution**
* Indicates concentration of population in small areas

### 🌡️ Climate Trends

* Shows **seasonal variation**
* Provides insight into **urban environmental conditions**

---

## 🔍 Key Insights

* High-density population clusters are concentrated in central Nairobi and informal settlements.
* Population distribution is highly uneven, reflecting **urban inequality**.
* Climate trends show consistent seasonal variability.
* High-density areas combined with environmental stress may increase **urban vulnerability**.

---

## 📁 Project Structure

```
geospatial-project/
│
├── data/
│   ├── kenya_pop.tif
│   └── nairobi_climate.csv
│
├── outputs/
│   ├── population.png
│   ├── population_histogram.png
│   └── climate_trend.png
│
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── raster_processing.py
│   ├── osm_loader.py
│   ├── climate_loader.py
│   ├── analysis.py
│   └── visualization.py
│
├── main.py
└── README.md
```

---

## ▶️ How to Run

### 1. Clone the repository

```
git clone <your-repo-link>
cd geospatial-project
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the project

```
python main.py
```

---

## 📦 Output

After running, results will be saved in:

```
outputs/
```

* `population.png` → Population density map
* `population_histogram.png` → Distribution analysis
* `climate_trend.png` → Temperature trends

---

## 🌱 Future Improvements

* Add **interactive maps (Folium / Leaflet)**
* Incorporate **air quality datasets**
* Build **urban vulnerability index**
* Include **machine learning models for prediction**

---

## 📜 License

This project uses publicly available datasets under:

* CC BY 4.0 (WorldPop, GHSL)
* ODbL (OpenStreetMap)

---

## 👨‍💻 Author

Mahakanth sai reddy Lakkireddy 
Geospatial Data Analysis | Urban Sustainability | Data Science

---

## ⭐ Acknowledgements

* WorldPop
* OpenStreetMap contributors
* Open-Meteo API
* European Commission (GHSL datasets)

---
