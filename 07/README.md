# 07 – Zaawansowana optymalizacja klasyfikatora Titanic | Advanced Titanic Classifier Optimization

[PL](#-wersja-polska-pl) | [EN](#-english-version-en)

---

## 🇵🇱 Wersja polska (PL)

Folder zawiera laboratorium nr 7 poświęcone inżynierii cech, analizie korelacji i redundancji oraz strojeniu hiperparametrów drzewa decyzyjnego (`DecisionTreeClassifier`) z wykorzystaniem `GridSearchCV` na zbiorze danych Titanic.

### Zawartość folderu

| Plik / Katalog | Opis |
| :--- | :--- |
| `Lab7-Zaawansowana Optymalizacja Klasyfikatora Titanic.ipynb` | Notatnik obejmujący budowę modelu bazowego, inżynierię cech, strojenie hiperparametrów i ewaluację modelu końcowego. |
| `Data/` | Zbiór danych źródłowych (`titanic-train.csv`). |

### Przebieg laboratorium

* **Kryteria sukcesu:** osiągnięcie `F1-Score > 0.720` dla klasy `1` (ocalali) oraz globalnego `Accuracy > 0.805` na zbiorze testowym (`test_size=0.4`, `random_state=0`, `support = 366`).
* **Etap 1 – Model referencyjny (Baseline):** drzewo decyzyjne (`criterion="entropy"`, `max_depth=3`) wytrenowane na surowych cechach `["Fare", "Pclass", "Gender", "Age", "SibSp"]` po kodowaniu płci i uzupełnieniu braków w `Age` średnią.
* **Etap 2 – Inżynieria cech i analiza korelacji:**
  * ekstrakcja tytułów (`Title`) z kolumny `Name` wyrażeniem regularnym ` ([A-Za-z]+)\.`, unifikacja tytułów rzadkich i francuskich oraz mapowanie liczbowe (`Mr: 1`, `Miss: 2`, `Mrs: 3`, `Master: 4`, `Rare: 5`);
  * utworzenie cech `FamilySize = SibSp + Parch + 1` oraz binarnej `IsAlone`;
  * korelacje z `Survived`: `Title` (`0.377`), `FamilySize` (`0.030`), `Age` (`-0.078`), `IsAlone` (`-0.194`) — `Title` okazał się znacznie silniejszym predyktorem niż `Age`.
* **Etap 3 – Optymalizacja parametrów (`GridSearchCV`):** przeszukiwanie siatki (`cv=5`, `scoring='f1'`) dla parametrów `max_depth`, `min_samples_leaf`, `class_weight` i `criterion` na zestawie `['Pclass', 'Gender', 'Title', 'Fare', 'FamilySize']` (najlepsze parametry: `class_weight='balanced'`, `criterion='entropy'`, `max_depth=5`, `min_samples_leaf=5`).
* **Etap 4 – Model finałowy:** połączenie selekcji cech `['Pclass', 'Gender', 'SibSp', 'Title', 'Fare']` (zastąpienie `Age` przez `Title` oraz ograniczenie redundancji) z rozszerzonym `GridSearchCV` (`cv=5`, `scoring='f1'`). Najlepsza konfiguracja: `class_weight='balanced'`, `criterion='gini'`, `max_depth=6`, `min_samples_leaf=5`.

### Porównanie wyników (zbiór testowy)

| Metryka | Model bazowy (Baseline) | Model finałowy | Cel |
| :--- | :---: | :---: | :---: |
| **Precision (klasa 1 – Przeżył)** | `0.735` | `0.726` | – |
| **Recall (klasa 1 – Przeżył)** | `0.662` | `0.754` | – |
| **F1-Score (klasa 1 – Przeżył)** | `0.696` | **`0.740`** | `> 0.720` |
| **F1-Score (klasa 0 – Nie przeżył)** | `0.845` | `0.852` | – |
| **Globalne Accuracy** | `0.795` | **`0.811`** | `> 0.805` |

### Wymagane biblioteki
`pandas`, `numpy`, `scikit-learn`, `re`

---

## EN English Version (EN)

This folder contains Lab 7, focused on feature engineering, correlation and redundancy analysis, and hyperparameter tuning of a `DecisionTreeClassifier` with `GridSearchCV` on the Titanic dataset.

### Folder Contents

| File / Directory | Description |
| :--- | :--- |
| `Lab7-Zaawansowana Optymalizacja Klasyfikatora Titanic.ipynb` | Notebook covering the baseline model, feature engineering, hyperparameter tuning, and final model evaluation. |
| `Data/` | Source dataset (`titanic-train.csv`). |

### Lab Workflow

* **Success Criteria:** achieve `F1-Score > 0.720` for class `1` (Survived) and overall `Accuracy > 0.805` on the test split (`test_size=0.4`, `random_state=0`, `support = 366`).
* **Stage 1 – Baseline Model:** `DecisionTreeClassifier` (`criterion="entropy"`, `max_depth=3`) trained on `["Fare", "Pclass", "Gender", "Age", "SibSp"]` after binary gender encoding and mean imputation for `Age`.
* **Stage 2 – Feature Engineering & Correlation Analysis:**
  * extracted `Title` from `Name` using the regex ` ([A-Za-z]+)\.`, grouped rare and French titles, and mapped them numerically (`Mr: 1`, `Miss: 2`, `Mrs: 3`, `Master: 4`, `Rare: 5`);
  * engineered `FamilySize = SibSp + Parch + 1` and binary `IsAlone`;
  * correlations with `Survived`: `Title` (`0.377`), `FamilySize` (`0.030`), `Age` (`-0.078`), `IsAlone` (`-0.194`), confirming `Title` as a much stronger predictor than raw `Age`.
* **Stage 3 – Hyperparameter Tuning (`GridSearchCV`):** 5-fold cross-validation (`scoring='f1'`) tuning `max_depth`, `min_samples_leaf`, `class_weight`, and `criterion` on `['Pclass', 'Gender', 'Title', 'Fare', 'FamilySize']` (best parameters: `class_weight='balanced'`, `criterion='entropy'`, `max_depth=5`, `min_samples_leaf=5`).
* **Stage 4 – Final Model:** combined feature selection `['Pclass', 'Gender', 'SibSp', 'Title', 'Fare']` (replacing `Age` with `Title` and reducing feature redundancy) with expanded `GridSearchCV` (`cv=5`, `scoring='f1'`). Best configuration: `class_weight='balanced'`, `criterion='gini'`, `max_depth=6`, `min_samples_leaf=5`.

### Results Comparison (Test Set)

| Metric | Baseline Model | Final Model | Target |
| :--- | :---: | :---: | :---: |
| **Precision (Class 1 – Survived)** | `0.735` | `0.726` | – |
| **Recall (Class 1 – Survived)** | `0.662` | `0.754` | – |
| **F1-Score (Class 1 – Survived)** | `0.696` | **`0.740`** | `> 0.720` |
| **F1-Score (Class 0 – Not Survived)** | `0.845` | `0.852` | – |
| **Overall Accuracy** | `0.795` | **`0.811`** | `> 0.805` |

### Requirements
`pandas`, `numpy`, `scikit-learn`, `re`
