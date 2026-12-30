# 04 – Regresja, klasyfikacja i wykrywanie anomalii | Regression, Classification & Anomaly Detection

[PL](#-wersja-polska-pl) | [EN](#-english-version-en)

---

## 🇵🇱 Wersja polska (PL)

Folder zawiera 5 laboratoriów z rozdziału 4, obejmujących podstawy uczenia maszynowego i modelowania predykcyjnego w Pythonie: regresję liniową i wielomianową, ocenę błędów dopasowania modeli, klasyfikację z użyciem drzew decyzyjnych w `scikit-learn` oraz wykrywanie anomalii metodą odległości euklidesowej z interaktywną wizualizacją 3D w Plotly.

### Zawartość folderu

| Plik / Katalog | Opis |
| :--- | :--- |
| `4.1.2.4 Lab - Simple Linear Regression in Python.ipynb` | Prosta regresja liniowa i predykcja rocznej sprzedaży netto na podstawie liczby sklepów. |
| `4.1.3.5 Lab - Decision Tree Classification.ipynb` | Budowa, wizualizacja i ewaluacja klasyfikatora drzewa decyzyjnego na zbiorze pasażerów Titanica. |
| `4.2.2.6 Lab - Evaluating Fit Errors in Linear Regression.ipynb` | Obliczanie metryk błędów dopasowania ($R^2$, MSE, MAE) dla modelu regresji liniowej. |
| `4.3.1.4 Lab - Internet Traffic Data Linear Regression.ipynb` | Modelowanie wzrostu ruchu internetowego za pomocą regresji liniowej, wielomianowej oraz nieliniowej (wykładniczej) i porównanie modeli. |
| `4.3.2.4 Lab - Internet Meter Anomaly Detection.ipynb` | Inżynieria cech oraz wykrywanie anomalii w pomiarach łącza internetowego z wykorzystaniem odległości euklidesowej i wykresów 3D. |
| `Data/` | Pliki źródłowe i pomocnicze wykorzystywane w notatnikach (`stores-dist.csv`, `stores-dist.txt`, `titanic-train.csv`, `titanic-test.csv`, `titanic_all.csv`, `titanic.dot`, `titanic.png`, `internet_traffic_hist.csv`, `rpi_data_processed.csv`). |
| `Images/` | Zasoby graficzne wykorzystywane w notatnikach. |

### Zakres laboratoriów

#### 1. `4.1.2.4` – Simple Linear Regression in Python
* Wczytanie zbioru `stores-dist.csv`, zmiana nazw kolumn (`sales`, `stores`), analiza korelacji (`corr(numeric_only=True)`) i usunięcie nieistotnej kolumny `district`.
* Wyznaczenie parametrów prostej regresji liniowej za pomocą `np.polyfit()` (nachylenie `m`, wyraz wolny `b`) oraz obliczenie centroidu zbioru danych (`x_mean`, `y_mean`).
* Wizualizacja wykresu rozrzutu, prostej regresji oraz oznaczonego centroidu w Matplotlib.
* Implementacja funkcji `predict()` do prognozowania sprzedaży netto dla zadanej liczby sklepów.

#### 2. `4.1.3.5` – Decision Tree Classification
* Wczytanie i przygotowanie danych `titanic-train.csv` (915 rekordów): kodowanie zmiennej `Gender` (`male`/`female` na `0`/`1`) oraz uzupełnianie braków w kolumnie `Age` wartością średnią (`fillna()`).
* Trenowanie klasyfikatora `DecisionTreeClassifier(criterion="entropy", max_depth=3)` w `scikit-learn` na cechach `Fare`, `Pclass`, `Gender`, `Age`, `SibSp`, ocena dokładności (`score()`) oraz eksport struktury drzewa do formatu Graphviz (`.dot` / `.png`).
* Zastosowanie wytrenowanego modelu na zbiorze testowym `titanic-test.csv` (393 rekordy) i weryfikacja skuteczności predykcji względem pełnego zbioru `titanic_all.csv`.
* Podział pełnego zbioru `titanic_all.csv` (1308 rekordów) na część treningową i testową (`train_test_split`, `test_size=0.40`) oraz porównanie wyników na obu podzbiorach.

#### 3. `4.2.2.6` – Evaluating Fit Errors in Linear Regression
* Wczytanie danych sprzedażowych (`stores-dist.txt`), oczyszczenie tabeli i zbudowanie modelu wielomianowego 1. stopnia za pomocą `np.poly1d(np.polyfit())`.
* Wyznaczenie metryk jakości dopasowania modelu z modułu `sklearn.metrics`: współczynnika determinacji $R^2$ (`r2_score`), błędu średniokwadratowego MSE (`mean_squared_error`) oraz średniego błędu bezwzględnego MAE (`mean_absolute_error`).

#### 4. `4.3.1.4` – Internet Traffic Data Linear Regression
* Wczytanie historycznych danych o ruchu internetowym (`internet_traffic_hist.csv`) i ich wizualizacja w Matplotlib (styl `fivethirtyeight`).
* Dopasowanie modeli regresji wielomianowej 1., 2. i 3. stopnia (`np.polyfit()`, `np.poly1d()`), wyznaczenie błędów bezwzględnych oraz błędu średniokwadratowego (MSE) dla każdego rzędu.
* Modelowanie nieliniowego wzrostu wykładniczego z użyciem `scipy.optimize.curve_fit` oraz porównanie jakości dopasowania modeli (`r2_score`).

#### 5. `4.3.2.4` – Internet Meter Anomaly Detection
* Inżynieria cech na zbiorze `rpi_data_processed.csv`: utworzenie `df_rates` z kolumnami `download_rate`, `upload_rate` oraz przekształcenie opóźnienia `Ping (ms)` na częstotliwość `ping_rate` w jednostkach `1/s`.
* Obliczenie średnich wartości cech, wyznaczenie odległości euklidesowej każdego pomiaru od punktu średniego oraz jej normalizacja do przedziału `[0, 1]`.
* Analiza rozkładu odległości na histogramie, wyznaczenie krzywej częstości alarmów (`alarm rate`) i dobór progu decyzyjnego (`threshold = 0.1`).
* Interaktywna wizualizacja 3D punktów pomiarowych oraz sferycznej granicy decyzyjnej w bibliotece Plotly.

### Wymagania
* Python 3, Jupyter Notebook / JupyterLab
* Biblioteki Python: `pandas`, `numpy`, `matplotlib`, `scikit-learn`, `scipy`, `plotly`
* Opcjonalnie: `Graphviz` *(do generowania grafiki drzewa decyzyjnego z pliku `.dot`)*

---

## EN English Version (EN)

This folder contains 5 labs from Chapter 4, covering machine learning and predictive modeling fundamentals in Python: linear and polynomial regression, model fit error evaluation, decision tree classification with `scikit-learn`, and Euclidean-distance anomaly detection with interactive 3D Plotly visualizations.

### Folder Contents

| File / Directory | Description |
| :--- | :--- |
| `4.1.2.4 Lab - Simple Linear Regression in Python.ipynb` | Simple linear regression and annual net sales prediction from store counts. |
| `4.1.3.5 Lab - Decision Tree Classification.ipynb` | Building, visualizing, and evaluating a decision tree classifier on the Titanic passenger dataset. |
| `4.2.2.6 Lab - Evaluating Fit Errors in Linear Regression.ipynb` | Computing fit error metrics ($R^2$, MSE, MAE) for a linear regression model. |
| `4.3.1.4 Lab - Internet Traffic Data Linear Regression.ipynb` | Modeling internet traffic growth with linear, polynomial, and nonlinear (exponential) regression and comparing models. |
| `4.3.2.4 Lab - Internet Meter Anomaly Detection.ipynb` | Feature engineering and anomaly detection on internet speed logs using Euclidean distance and 3D plots. |
| `Data/` | Source and helper files used in the notebooks (`stores-dist.csv`, `stores-dist.txt`, `titanic-train.csv`, `titanic-test.csv`, `titanic_all.csv`, `titanic.dot`, `titanic.png`, `internet_traffic_hist.csv`, `rpi_data_processed.csv`). |
| `Images/` | Image assets referenced in the notebooks. |

### Lab Overview

#### 1. `4.1.2.4` – Simple Linear Regression in Python
* Loaded `stores-dist.csv`, renamed columns (`sales`, `stores`), inspected correlations (`corr(numeric_only=True)`), and dropped the irrelevant `district` column.
* Computed linear regression parameters via `np.polyfit()` (slope `m`, intercept `b`) and calculated the dataset centroid (`x_mean`, `y_mean`).
* Plotted the scatter data, regression line, and centroid marker in Matplotlib.
* Implemented a `predict()` function to forecast net sales for a given number of stores.

#### 2. `4.1.3.5` – Decision Tree Classification
* Loaded and preprocessed `titanic-train.csv` (915 records): encoded `Gender` (`male`/`female` to `0`/`1`) and imputed missing `Age` values with the mean (`fillna()`).
* Trained a `DecisionTreeClassifier(criterion="entropy", max_depth=3)` in `scikit-learn` on `Fare`, `Pclass`, `Gender`, `Age`, and `SibSp`, evaluated accuracy (`score()`), and exported the tree to Graphviz (`.dot` / `.png`).
* Evaluated the trained model on `titanic-test.csv` (393 records) and verified predictions against the full `titanic_all.csv` dataset.
* Split `titanic_all.csv` (1308 records) with `train_test_split` (`test_size=0.40`) and compared performance across subsets.

#### 3. `4.2.2.6` – Evaluating Fit Errors in Linear Regression
* Loaded sales data (`stores-dist.txt`), cleaned the table, and fit a degree-1 polynomial model using `np.poly1d(np.polyfit())`.
* Computed fit metrics from `sklearn.metrics`: coefficient of determination $R^2$ (`r2_score`), mean squared error MSE (`mean_squared_error`), and mean absolute error MAE (`mean_absolute_error`).

#### 4. `4.3.1.4` – Internet Traffic Data Linear Regression
* Loaded historical internet traffic data (`internet_traffic_hist.csv`) and plotted it in Matplotlib (`fivethirtyeight` style).
* Fit degree-1, degree-2, and degree-3 polynomial regressions (`np.polyfit()`, `np.poly1d()`), calculating absolute errors and MSE for each order.
* Modeled nonlinear exponential growth using `scipy.optimize.curve_fit` and compared model fit quality (`r2_score`).

#### 5. `4.3.2.4` – Internet Meter Anomaly Detection
* Engineered features from `rpi_data_processed.csv`: built `df_rates` with `download_rate` and `upload_rate`, and converted `Ping (ms)` into `ping_rate` (`1/s`).
* Computed feature means, Euclidean distance of each sample from the mean point, and normalized distances to `[0, 1]`.
* Analyzed distance distributions via histogram, plotted the alarm rate curve, and selected a decision threshold (`threshold = 0.1`).
* Built an interactive 3D Plotly visualization of measurement points and the spherical decision boundary.

### Requirements
* Python 3, Jupyter Notebook / JupyterLab
* Python libraries: `pandas`, `numpy`, `matplotlib`, `scikit-learn`, `scipy`, `plotly`
* Optional: `Graphviz` *(for rendering the decision tree graphic from `.dot`)*
