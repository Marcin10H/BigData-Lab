# IoT Fundamentals: Big Data & Analytics – Laboratoria | Labs

[PL](#-wersja-polska-pl) | [EN](#-english-version-en)

> **⚠️ Ważne / Important:** W repozytorium znajdują się wyłącznie pliki **`.ipynb`** oraz **`.py`** (bez dużych zbiorów danych `Data/`, baz `.db`, części plików `.csv` ani zasobów `Images/` ze względu na rozmiar / porządek repozytorium).  
> This repository contains **`.ipynb` and `.py` files only** (large datasets, `Data/` folders, `.db`/`.csv` files, and `Images/` assets are omitted due to size / repository cleanliness).

---

## 🇵🇱 Wersja polska (PL)

Repozytorium zawiera komplet zrealizowanych notatników Jupyter oraz skryptów pomocniczych z kursu **IoT Fundamentals: Big Data & Analytics** (Cisco Networking Academy / Analityka Big Data). Materiały obejmują drogę od podstaw języka Python, przez przetwarzanie danych w Pandas i SQLite, statystykę, regresję i klasyfikację, aż po wizualizację geoprzestrzenną, wizję komputerową na Raspberry Pi oraz optymalizację modeli.

### Spis modułów

| Folder | Moduł / Temat | Główne zagadnienia i narzędzia |
| :--- | :--- | :--- |
| [`01/`](01/) | Podstawy języka Python | 15 zadań praktycznych: struktury danych, funkcje, `lambda`/`map`/`filter`, OOP (`Elevator`). |
| [`02/`](02/) | Analiza danych w Pandas i bazy SQLite | `DataFrame`, `speedtest-cli`, `csvkit`, `sqlite3`, `JOIN`, mapy w `folium`. |
| [`03/`](03/) | Statystyka opisowa, korelacja i wizualizacja | `describe()`, korelacja Pearsona, `seaborn.heatmap()`, `matplotlib` (`fivethirtyeight`). |
| [`04/`](04/) | Regresja, klasyfikacja i detekcja anomalii | `polyfit`, `curve_fit`, `DecisionTreeClassifier`, Graphviz, odległość euklidesowa, 3D `plotly`. |
| [`05/`](05/) | Wizualizacja danych i analiza jakości łącza | SQLite + GeoJSON, obsługa anomalii, `folium.Choropleth`, ocena zgodności z progami. |
| [`06/`](06/) | Przetwarzanie obrazu i uczenie maszynowe | `raspistill`, `picamera`, detekcja zmian (OpenCV), Haar Cascade, standaryzacja 64×64, SVM. |
| [`07/`](07/) | Zaawansowana optymalizacja klasyfikatora Titanic | Inżynieria cech (`Title`, `FamilySize`, `IsAlone`), `GridSearchCV`, optymalizacja `F1-Score` i `Accuracy`. |

### Środowisko i wymagania
* **Język i środowisko:** Python 3, Jupyter Notebook / JupyterLab.
* **Kluczowe biblioteki:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `folium`, `plotly`, `opencv-python` (`cv2`).
* **Dodatkowe zasoby / sprzęt:** `sqlite3` (biblioteka standardowa), opcjonalnie `Graphviz`, `speedtest-cli`, `csvkit`; laboratoria sprzętowe z modułu `06/` (`raspistill`, `picamera`) są projektowane pod Raspberry Pi z modułem kamery V2.

### Uwagi organizacyjne
* Każdy katalog zawiera osobny plik `README.md` (w wersjach `PL` oraz `EN`) z opisem plików, przebiegu ćwiczeń i wyników.
* Do pełnego uruchomienia części notatników wymagane jest samodzielne dostarczenie lokalnych plików źródłowych (np. `Data/`, `.csv`, `.db`, `Images/`).

---

## EN English Version (EN)

> **⚠️Important:**  This repository contains **`.ipynb` and `.py` files only** (large datasets, `Data/` folders, `.db`/`.csv` files, and `Images/` assets are omitted due to size / repository cleanliness).

This repository collects Jupyter notebooks and helper scripts from the **IoT Fundamentals: Big Data & Analytics** course. It progresses from Python fundamentals, Pandas/SQLite workflows, statistics, regression, and classification to geospatial choropleth mapping, Raspberry Pi computer vision, and classifier optimization.

### Modules Overview

| Folder | Module / Topic | Core Topics & Tools |
| :--- | :--- | :--- |
| [`01/`](01/) | Python Basics | 15 exercises: data structures, functions, `lambda`/`map`/`filter`, OOP (`Elevator`). |
| [`02/`](02/) | Data Analysis with Pandas & SQLite | `DataFrame`, `speedtest-cli`, `csvkit`, `sqlite3`, `JOIN`, `folium` maps. |
| [`03/`](03/) | Descriptive Statistics, Correlation & Visualization | `describe()`, Pearson correlation, `seaborn.heatmap()`, `matplotlib` (`fivethirtyeight`). |
| [`04/`](04/) | Regression, Classification & Anomaly Detection | `polyfit`, `curve_fit`, `DecisionTreeClassifier`, Graphviz, Euclidean distance, 3D `plotly`. |
| [`05/`](05/) | Data Visualization & Compliance | SQLite + GeoJSON, anomaly cleanup, `folium.Choropleth`, threshold compliance. |
| [`06/`](06/) | Image Processing & Machine Learning | `raspistill`, `picamera`, OpenCV change detection, Haar Cascade, 64×64 standardization, SVM. |
| [`07/`](07/) | Advanced Titanic Classifier Optimization | Feature engineering (`Title`, `FamilySize`, `IsAlone`), `GridSearchCV`, `F1-Score` & `Accuracy` tuning. |

### Environment & Requirements
* **Runtime:** Python 3, Jupyter Notebook / JupyterLab.
* **Core Libraries:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `folium`, `plotly`, `opencv-python` (`cv2`).
* **Additional Tools / Hardware:** `sqlite3` (standard library), optional `Graphviz`, `speedtest-cli`, `csvkit`; hardware-focused labs in `06/` (`raspistill`, `picamera`) target a Raspberry Pi with a Camera V2 module.

### Repository Notes
* Each module folder includes its own bilingual (`PL` / `EN`) `README.md` detailing files, procedures, and outputs.
* Running some notebooks locally requires placing the corresponding source files (`Data/`, `.csv`, `.db`, `Images/`) in their expected relative paths.
