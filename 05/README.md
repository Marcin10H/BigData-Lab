# 05 – Wizualizacja danych i analiza jakości łącza | Data Visualization & Compliance

[PL](#-wersja-polska-pl) | [EN](#-english-version-en)

---

## 🇵🇱 Wersja polska (PL)

Folder zawiera laboratoria z modułu 5 kursu **IoT Fundamentals: Big Data & Analytics**, poświęcone zaawansowanej wizualizacji danych geoprzestrzennych na interaktywnych mapach oraz statystycznej ocenie jakości łącza internetowego.

### Zawartość folderu

| Plik / Katalog | Opis |
| :--- | :--- |
| `5.3.1.4 Lab - Advanced Data Visualization.ipynb` | Łączenie danych z bazy SQLite i GeoJSON, wykrywanie anomalii oraz tworzenie mapy kartogramowej (choropleth) w `folium`. |
| `5.3.1.5 Lab - Internet Speed Compliance.ipynb` | Czyszczenie pomiarów z Raspberry Pi, analiza statystyczna oraz wizualizacja zgodności prędkości łącza z progami akceptowalności. |
| `folium_utils.py` | Moduł pomocniczy konwertujący dane geoprzestrzenne do formatu GeoJSON i generujący warstwy `folium.Choropleth`. |
| `mapa_UK.html` | Wstępna interaktywna mapa Wielkiej Brytanii (przed korektą przedziałów kolorystycznych po usunięciu anomalii). |
| `mapa_UK_final.html` | Finalna interaktywna mapa średniego czasu ping (`Average_p`) z poprawnie dobranymi przedziałami (`bins`). |
| `rpi_data_processed.csv` | Oczyszczony zbiór danych pomiarowych wygenerowany w laboratorium `5.3.1.5`. |
| `Data/` | Pliki źródłowe (`InternetSpeed.db`, `LA_Poligons.json`, `rpi_data_compact.csv`). |
| `Images/` | Zasoby graficzne wykorzystywane w notatnikach. |

### Przegląd laboratoriów

#### 1. `5.3.1.4` – Advanced Data Visualization
* **Źródła danych:** tabela `average_speed` z bazy SQLite (`./Data/InternetSpeed.db`) oraz granice jednostek administracyjnych Anglii (`./Data/LA_Poligons.json`).
* **Czyszczenie i diagnostyka:** wykrycie niezgodności liczby rekordów (`Length mismatch 326 325`) oraz zidentyfikowanie na wykresie liniowym błędnego wiersza (indeks `45`: `LA_code = DateTime`, `Average_p = 0.0`).
* **Wizualizacja:** po usunięciu anomalii i ograniczeniu zakresu danych do 51 wierszy wygenerowano mapę wstępną (`mapa_UK.html`), a następnie przeliczono na nowo minimum (`~8.15 ms`) i przedziały (`np.linspace`, 6 klas), uzyskując finalną mapę kartogramową (`mapa_UK_final.html`).

#### 2. `5.3.1.5` – Internet Speed Compliance
* **Przygotowanie danych:** wczytanie `rpi_data_compact.csv`, usunięcie nadmiarowej kolumny indeksu oraz braków (`NaN`), konwersja kolumn `Ping (ms)` i `Download (Mbit/s)` na typ `float` oraz zapis do `rpi_data_processed.csv`.
* **Przyjęte progi akceptowalności:**
  * Ping: `≤ 20 ms`
  * Download: `≥ 88 Mbit/s`
  * Upload: `≥ 13 Mbit/s`
* **Wyniki analizy statystycznej:**

| Parametr | Średnia ± odch. std. | Odległość progu od średniej | Pomiary poza normą |
| :--- | :---: | :---: | :---: |
| **Ping (ms)** | `21.12 ± 5.16` | `0.22 σ` | `57.21%` (> 20 ms) |
| **Download (Mbit/s)** | `90.45 ± 3.47` | `-0.71 σ` | `11.00%` (< 88 Mbit/s) |
| **Upload (Mbit/s)** | `13.70 ± 1.08` | `-0.65 σ` | `7.88%` (< 13 Mbit/s) |

* **Wspólne naruszenia progów:** wszystkie 3 parametry naraz: `0.74%`, Ping + Download: `6.39%`, Ping + Upload: `4.90%`, Upload + Download: `1.34%`.

### Wymagane biblioteki
`pandas`, `numpy`, `sqlite3`, `matplotlib`, `seaborn`, `folium`

---

## EN English Version (EN)

This folder contains Chapter 5 labs from the **IoT Fundamentals: Big Data & Analytics** course, covering geospatial data visualization with interactive maps and statistical evaluation of internet connection compliance.

### Folder Contents

| File / Directory | Description |
| :--- | :--- |
| `5.3.1.4 Lab - Advanced Data Visualization.ipynb` | Combining SQLite and GeoJSON data, detecting anomalies, and generating interactive choropleth maps with `folium`. |
| `5.3.1.5 Lab - Internet Speed Compliance.ipynb` | Cleaning Raspberry Pi speed test logs, computing descriptive statistics, and plotting compliance against acceptable thresholds. |
| `folium_utils.py` | Helper module converting polygon DataFrames into GeoJSON `FeatureCollection` objects and rendering `folium.Choropleth` layers. |
| `mapa_UK.html` | Initial interactive UK map (before recalculating color bins after anomaly removal). |
| `mapa_UK_final.html` | Final interactive choropleth map of average ping (`Average_p`) with recalculated bin ranges. |
| `rpi_data_processed.csv` | Cleaned speed test dataset exported from lab `5.3.1.5`. |
| `Data/` | Source datasets (`InternetSpeed.db`, `LA_Poligons.json`, `rpi_data_compact.csv`). |
| `Images/` | Image assets referenced in the notebooks. |

### Lab Overview

#### 1. `5.3.1.4` – Advanced Data Visualization
* **Data Sources:** `average_speed` table from SQLite (`./Data/InternetSpeed.db`) and England Local Authority boundaries (`./Data/LA_Poligons.json`).
* **Data Cleaning & Diagnostics:** resolved a `Length mismatch 326 325` error by plotting `Average_p` and identifying an anomalous row (index `45`: `LA_code = DateTime`, `Average_p = 0.0`).
* **Mapping:** removed the faulty row, resized the DataFrame to 51 rows for browser rendering compatibility, saved the initial map (`mapa_UK.html`), and recalculated the minimum (`~8.15 ms`) and 6 evenly spaced bins (`np.linspace`) to generate `mapa_UK_final.html`.

#### 2. `5.3.1.5` – Internet Speed Compliance
* **Data Preparation:** loaded `rpi_data_compact.csv`, dropped the extra index column and `NaN` rows, cast `Ping (ms)` and `Download (Mbit/s)` to `float`, and saved the cleaned output to `rpi_data_processed.csv`.
* **Acceptable Thresholds:**
  * Ping: `≤ 20 ms`
  * Download: `≥ 88 Mbit/s`
  * Upload: `≥ 13 Mbit/s`
* **Statistical Summary:**

| Metric | Mean ± Std Dev | Distance to Threshold | Unacceptable Measurements |
| :--- | :---: | :---: | :---: |
| **Ping (ms)** | `21.12 ± 5.16` | `0.22 σ` | `57.21%` (> 20 ms) |
| **Download (Mbit/s)** | `90.45 ± 3.47` | `-0.71 σ` | `11.00%` (< 88 Mbit/s) |
| **Upload (Mbit/s)** | `13.70 ± 1.08` | `-0.65 σ` | `7.88%` (< 13 Mbit/s) |

* **Combined Threshold Failures:** all 3 metrics: `0.74%`, Ping & Download: `6.39%`, Ping & Upload: `4.90%`, Upload & Download: `1.34%`.

### Requirements
`pandas`, `numpy`, `sqlite3`, `matplotlib`, `seaborn`, `folium`
