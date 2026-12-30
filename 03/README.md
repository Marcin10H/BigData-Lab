# 03 – Statystyka opisowa, analiza korelacji i wizualizacja danych | Descriptive Statistics, Correlation Analysis & Data Visualization

[PL](#-wersja-polska-pl) | [EN](#-english-version-en)

---

## 🇵🇱 Wersja polska (PL)

Folder zawiera 3 laboratoria z rozdziału 3, obejmujące obliczanie statystyk opisowych w Pandas, analizę korelacji liniowej (Pearsona) wraz z wizualizacją na mapach ciepła w Seaborn oraz czyszczenie, analizę i zaawansowaną wizualizację danych z pomiarów sieciowych w Matplotlib.

### Zawartość folderu

| Plik / Katalog | Opis |
| :--- | :--- |
| `3.1.1.3 Lab - Descriptive Statistics in Python.ipynb` | Wyznaczanie statystyk opisowych i rozkładu częstości na zbiorze pomiarów wagi produktu. |
| `3.1.2.4 Lab - Correlation Analysis in Python.ipynb` | Analiza korelacji zmiennych na zbiorze `brainsize.txt` oraz wizualizacja w Matplotlib i Seaborn. |
| `3.2.1.5 Lab - Internet Meter Visualization.ipynb` | Czyszczenie danych z pomiarów łącza, podstawowa analiza statystyczna oraz tworzenie wykresów w Matplotlib. |
| `Data/` | Pliki źródłowe wykorzystywane w notatnikach (`rpi_describe.csv`, `brainsize.txt`, `rpi_data_compact.csv`). |
| `Images/` | Zasoby graficzne wykorzystywane w notatnikach. |
| `rpi_data_processed.csv` | Oczyszczony plik wynikowy wygenerowany w laboratorium `3.2.1.5`. |

### Zakres laboratoriów

#### 1. `3.1.1.3` – Descriptive Statistics in Python
* Wczytanie zbioru `rpi_describe.csv` (10 000 pomiarów wagi) do `DataFrame` oraz inspekcja danych (`head()`, `tail()`, `describe()`).
* Tworzenie kolumn pochodnych: zaokrąglanie wartości (`round(2)`) oraz wyliczanie odchylenia od wartości docelowej (`diff`).
* Obliczanie podstawowych miar statystycznych (`count`, `mean`, `median`, `std`, `min`, `max`, rozstęp) i formatowanie komunikatów tekstowych metodą `format()`.
* Wyznaczenie rozkładu częstości (`value_counts()`, `to_frame()`, `reset_index()`) i wykreślenie go na wykresie punktowym w Matplotlib.

#### 2. `3.1.2.4` – Correlation Analysis in Python
* Wczytanie zbioru `brainsize.txt` (40 rekordów: płeć, wyniki testów IQ `FSIQ`/`VIQ`/`PIQ`, wzrost, waga, rozmiar mózgu `MRI_Count`) oraz podsumowanie danych (`describe()`).
* Podział danych według płci (`menDf`, `womenDf`), obliczenie średniego wyniku IQ i wykreślenie wykresów rozrzutu (`plt.scatter()`) względem `MRI_Count`.
* Wyznaczenie macierzy korelacji Pearsona (`corr(method='pearson', numeric_only=True)`) dla całego zbioru oraz osobno dla kobiet i mężczyzn.
* Wizualizacja macierzy korelacji w postaci map ciepła (`sns.heatmap()`) z użyciem biblioteki Seaborn.

#### 3. `3.2.1.5` – Internet Meter Visualization
* Wczytanie zbioru `rpi_data_compact.csv`, usunięcie nadmiarowej kolumny indeksowej (`drop`), identyfikacja braków danych (`isnull().sum()`) oraz usunięcie niekompletnych wierszy (`dropna()`, redukcja z 680 do 673 rekordów).
* Konwersja typów kolumn `Ping (ms)` i `Download (Mbit/s)` na `float` (`apply` + `lambda`), zmiana kolejności kolumn (`reindex`) i zapis oczyszczonego zbioru do `rpi_data_processed.csv`.
* Wyznaczenie średnich, odchyleń standardowych, wartości minimalnych i maksymalnych (`describe()`, `argmin()`, `argmax()`, `loc`/`iloc` do odczytu daty i godziny ekstremów) oraz macierzy korelacji między parametrami łącza.
* Wizualizacja przebiegów ping, download i upload w czasie w Matplotlib: konfiguracja stylów linii i punktów, dodanie legendy, etykiet osi, tytułu, zmiana motywu na `fivethirtyeight` oraz tworzenie histogramów.

### Wymagania
* Python 3, Jupyter Notebook / JupyterLab
* Biblioteki Python: `pandas`, `numpy`, `matplotlib`, `seaborn`

---

## EN English Version (EN)

This folder contains 3 labs from Chapter 3, covering descriptive statistics in Pandas, linear correlation analysis (Pearson) with Seaborn heatmaps, and cleaning, analyzing, and visualizing network measurement data in Matplotlib.

### Folder Contents

| File / Directory | Description |
| :--- | :--- |
| `3.1.1.3 Lab - Descriptive Statistics in Python.ipynb` | Computing descriptive statistics and frequency distributions on product weight measurements. |
| `3.1.2.4 Lab - Correlation Analysis in Python.ipynb` | Correlation analysis on `brainsize.txt` with Matplotlib and Seaborn visualizations. |
| `3.2.1.5 Lab - Internet Meter Visualization.ipynb` | Cleaning internet speed logs, basic statistical analysis, and plotting in Matplotlib. |
| `Data/` | Source datasets used in the notebooks (`rpi_describe.csv`, `brainsize.txt`, `rpi_data_compact.csv`). |
| `Images/` | Image assets referenced in the notebooks. |
| `rpi_data_processed.csv` | Cleaned output dataset generated in lab `3.2.1.5`. |

### Lab Overview

#### 1. `3.1.1.3` – Descriptive Statistics in Python
* Loaded `rpi_describe.csv` (10,000 weight measurements) into a `DataFrame` and inspected records (`head()`, `tail()`, `describe()`).
* Created derived columns: rounding values (`round(2)`) and calculating deviation from a target value (`diff`).
* Computed core summary statistics (`count`, `mean`, `median`, `std`, `min`, `max`, range) and formatted text summaries with `format()`.
* Calculated frequency distributions (`value_counts()`, `to_frame()`, `reset_index()`) and plotted them as a scatter chart in Matplotlib.

#### 2. `3.1.2.4` – Correlation Analysis in Python
* Loaded `brainsize.txt` (40 records: gender, IQ scores `FSIQ`/`VIQ`/`PIQ`, height, weight, `MRI_Count`) and summarized the dataset (`describe()`).
* Split data by gender (`menDf`, `womenDf`), computed average IQ scores, and plotted scatter charts (`plt.scatter()`) against `MRI_Count`.
* Computed Pearson correlation matrices (`corr(method='pearson', numeric_only=True)`) overall and separately for men and women.
* Visualized correlation matrices as heatmaps (`sns.heatmap()`) using Seaborn.

#### 3. `3.2.1.5` – Internet Meter Visualization
* Loaded `rpi_data_compact.csv`, dropped the redundant index column (`drop`), checked missing values (`isnull().sum()`), and removed incomplete rows (`dropna()`, reducing from 680 to 673 records).
* Cast `Ping (ms)` and `Download (Mbit/s)` to `float` (`apply` + `lambda`), reordered columns (`reindex`), and exported the cleaned dataset to `rpi_data_processed.csv`.
* Extracted means, standard deviations, and min/max values (`describe()`, `argmin()`, `argmax()`, `loc`/`iloc` for extreme timestamps) along with metric correlations.
* Plotted ping, download, and upload time series in Matplotlib: line/marker styling, legends, axis labels, titles, switching to the `fivethirtyeight` style, and histograms.

### Requirements
* Python 3, Jupyter Notebook / JupyterLab
* Python libraries: `pandas`, `numpy`, `matplotlib`, `seaborn`
