# 02 – Analiza danych w Pandas i bazy danych SQLite | Data Analysis with Pandas & SQLite Databases

[PL](#-wersja-polska-pl) | [EN](#-english-version-en)

---

## 🇵🇱 Wersja polska (PL)

Folder zawiera 4 laboratoria z rozdziału 2, obejmujące pracę z danymi tabelarycznymi w bibliotece Pandas, zbieranie i czyszczenie danych z pomiarów sieciowych, tworzenie wizualizacji oraz obsługę relacyjnych baz danych SQLite w Pythonie.

### Zawartość folderu

| Plik / Katalog | Opis |
| :--- | :--- |
| `2.2.4.5 Lab - San Francisco Crime.ipynb` | Eksploracja, filtrowanie i wizualizacja danych o przestępczości w San Francisco. |
| `2.5.1.4 Lab - Internet Meter Data Analysis.ipynb` | Pomiary prędkości łącza (`speedtest-cli`), zapis do CSV oraz czyszczenie danych w Pandas. |
| `2.5.2.4 Lab - Working With Python and SQLite.ipynb` | Import CSV do bazy SQLite i wykonywanie zapytań SQL w Pythonie. |
| `2.5.2.5 Lab - Internet Meter SQL.ipynb` | Przetwarzanie danych z bazy SQLite, agregacja średnich w Pandas oraz łączenie tabel przez `JOIN`. |
| `Data/` | Pliki źródłowe i wynikowe CSV (m.in. `Map-Crime_Incidents-Previous_Three_Months.csv`, `rpi_data_long.csv`, `rpi_data_compact.csv`, `LA_wifi_speed_UK.csv`, `LA_population.csv`). |
| `Images/` | Zasoby graficzne wykorzystywane w notatnikach. |
| `coworkers.csv`, `phonebook.db`, `InternetSpeed.db` | Pliki danych i bazy SQLite wykorzystywane w laboratoriach bazodanowych. |
| `rpi_data_test.csv`, `test.txt` | Pliki testowe wygenerowane podczas ćwiczeń z zapisu danych. |

### Zakres laboratoriów

#### 1. `2.2.4.5` – San Francisco Crime
* Wczytanie zbioru `Map-Crime_Incidents-Previous_Three_Months.csv` (30 760 rekordów, 12 kolumn) do `DataFrame`.
* Przygotowanie danych: wyodrębnienie kolumn `Month` i `Day` z pola `Date` (`apply` + `lambda`) oraz usunięcie zbędnych kolumn (`IncidntNum`, `Location`).
* Analiza danych: zliczanie kategorii przestępstw i dzielnic (`value_counts()`), filtrowanie podzbiorów przez indeksowanie logiczne (incydenty i włamania w sierpniu) oraz metodę `query()` (dane z 4 lipca).
* Wizualizacja: wykresy punktowe współrzędnych geograficznych w Matplotlib (z podziałem kolorystycznym na dzielnice `PdDistrictCode`) oraz mapa interaktywna w Folium (`OpenStreetMap` z markerami `CircleMarker`).

#### 2. `2.5.1.4` – Internet Meter Data Analysis
* Zbieranie danych: generowanie znaczników czasu (`datetime`, `strftime`), uruchamianie `speedtest-cli --simple` przez moduł `subprocess`, zapis wyników w pętli do pliku CSV (`csv.writer`) i odczyt (`csv.reader`).
* Czyszczenie danych na zbiorze `rpi_data_long.csv`: zmiana nazw kolumn (`Ping (ms)`, `Download (Mbit/s)`, `Upload (Mbit/s)`), usunięcie nadmiarowych kolumn z opisami i jednostkami, rozdzielenie `Datetime` na osobne kolumny `Date` i `Time` (`pd.to_datetime`) oraz eksport do `rpi_data_compact.csv`.

#### 3. `2.5.2.4` – Working with Python and SQLite
* Import danych z pliku `coworkers.csv` do bazy `phonebook.db` za pomocą narzędzia `csvsql` (`csvkit`).
* Łączenie się z bazą w Pythonie (`sqlite3.connect`, `cursor()`) oraz wykonywanie zapytań `SELECT` z warunkami `WHERE`, `OR` i `LIKE`.

#### 4. `2.5.2.5` – Internet Meter SQL
* Załadowanie danych `LA_wifi_speed_UK.csv` do bazy `InternetSpeed.db` (`df.to_sql`) oraz sortowanie i próbkowanie rekordów (`ORDER BY DateTime`, `ORDER BY RANDOM()`, `LIMIT`).
* Wyodrębnienie kodów obszarów z `cur.description` i wykreślenie przebiegów ping/download/upload dla wybranego obszaru w Matplotlib.
* Obliczenie średnich prędkości (`SELECT AVG(...)`) dla każdego obszaru, zapis wyników w `DataFrame`, wykreślenie średnich oraz eksport do nowej tabeli `average_speed` w SQLite.
* Import tabeli `LA_population` (`LA_population.csv`) i połączenie jej z `average_speed` zapytaniem SQL `JOIN`.

### Wymagania
* Python 3, Jupyter Notebook / JupyterLab
* Biblioteki Python: `pandas`, `numpy`, `matplotlib`, `folium`, `sqlite3` *(biblioteka standardowa)*
* Narzędzia dodatkowe: `speedtest-cli`, `csvkit` (`csvsql`)

---

## EN English Version (EN)

This folder contains 4 labs from Chapter 2, covering tabular data analysis with Pandas, collecting and cleaning network speed measurements, data visualization, and working with relational SQLite databases in Python.

### Folder Contents

| File / Directory | Description |
| :--- | :--- |
| `2.2.4.5 Lab - San Francisco Crime.ipynb` | Exploring, filtering, and visualizing San Francisco crime incident data. |
| `2.5.1.4 Lab - Internet Meter Data Analysis.ipynb` | Measuring internet speed (`speedtest-cli`), saving logs to CSV, and cleaning data with Pandas. |
| `2.5.2.4 Lab - Working With Python and SQLite.ipynb` | Importing CSV files into SQLite and executing SQL queries from Python. |
| `2.5.2.5 Lab - Internet Meter SQL.ipynb` | Processing SQLite data, aggregating averages in Pandas, and combining tables with SQL `JOIN`. |
| `Data/` | Source and output CSV files (e.g., `Map-Crime_Incidents-Previous_Three_Months.csv`, `rpi_data_long.csv`, `rpi_data_compact.csv`, `LA_wifi_speed_UK.csv`, `LA_population.csv`). |
| `Images/` | Image assets referenced in the notebooks. |
| `coworkers.csv`, `phonebook.db`, `InternetSpeed.db` | Data files and SQLite databases used in the database labs. |
| `rpi_data_test.csv`, `test.txt` | Test files generated during file-writing exercises. |

### Lab Overview

#### 1. `2.2.4.5` – San Francisco Crime
* Loaded `Map-Crime_Incidents-Previous_Three_Months.csv` (30,760 records, 12 columns) into a `DataFrame`.
* Data preparation: extracted `Month` and `Day` columns from `Date` (`apply` + `lambda`) and dropped unnecessary columns (`IncidntNum`, `Location`).
* Data analysis: counted crime categories and districts (`value_counts()`), filtered subsets via boolean indexing (August incidents and burglaries), and queried records with `query()` (July 4th data).
* Visualization: plotted geographic coordinates in Matplotlib (color-coded by `PdDistrictCode`) and created an interactive Folium map (`OpenStreetMap` with `CircleMarker` overlays).

#### 2. `2.5.1.4` – Internet Meter Data Analysis
* Data collection: generated timestamps (`datetime`, `strftime`), executed `speedtest-cli --simple` via `subprocess`, logged results in a loop to CSV (`csv.writer`), and read them back (`csv.reader`).
* Data cleaning on `rpi_data_long.csv`: renamed columns (`Ping (ms)`, `Download (Mbit/s)`, `Upload (Mbit/s)`), dropped redundant label/unit columns, split `Datetime` into separate `Date` and `Time` columns (`pd.to_datetime`), and exported `rpi_data_compact.csv`.

#### 3. `2.5.2.4` – Working with Python and SQLite
* Imported `coworkers.csv` into `phonebook.db` using `csvsql` (`csvkit`).
* Connected to the database in Python (`sqlite3.connect`, `cursor()`) and ran `SELECT` queries with `WHERE`, `OR`, and `LIKE` clauses.

#### 4. `2.5.2.5` – Internet Meter SQL
* Loaded `LA_wifi_speed_UK.csv` into `InternetSpeed.db` (`df.to_sql`), then sorted and sampled records (`ORDER BY DateTime`, `ORDER BY RANDOM()`, `LIMIT`).
* Extracted area codes from `cur.description` and plotted ping/download/upload time series for a selected area in Matplotlib.
* Computed average speeds (`SELECT AVG(...)`) per area, stored results in a `DataFrame`, plotted the averages, and exported them to a new `average_speed` table in SQLite.
* Imported `LA_population` (`LA_population.csv`) and merged it with `average_speed` using a SQL `JOIN`.

### Requirements
* Python 3, Jupyter Notebook / JupyterLab
* Python libraries: `pandas`, `numpy`, `matplotlib`, `folium`, `sqlite3` *(standard library)*
* Additional tools: `speedtest-cli`, `csvkit` (`csvsql`)
