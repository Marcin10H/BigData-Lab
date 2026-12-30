# 06 – Przetwarzanie obrazu i uczenie maszynowe | Image Processing & Machine Learning

[PL](#-wersja-polska-pl) | [EN](#-english-version-en)

---

## 🇵🇱 Wersja polska (PL)

Folder zawiera laboratoria z modułu 6 kursu **IoT Fundamentals: Big Data & Analytics**, poświęcone konfiguracji kamery Raspberry Pi, podstawom wizji komputerowej (wykrywanie zmian w obrazie) oraz klasyfikacji obrazu z wykorzystaniem uczenia maszynowego (wykrywanie twarzy i uśmiechu).

### Zawartość folderu

| Plik / Katalog | Opis |
| :--- | :--- |
| `6.4.1.2 Lab - Install and Test the Raspberry Pi Camera.ipynb` | Instalacja i testowanie modułu kamery Raspberry Pi V2 z poziomu powłoki (`raspistill`) oraz Pythona (`picamera`). |
| `6.4.1.3 Lab - Image Processing Change Detection.ipynb` | Wprowadzenie do cyfrowego przetwarzania obrazu oraz wykrywanie ruchu poprzez odejmowanie uśrednionego modelu tła w OpenCV. |
| `6.4.1.4 Lab - Smile Detection.ipynb` | Potok przetwarzania obrazu (detekcja twarzy Haar Cascade, standaryzacja 64×64 px) i klasyfikacja uśmiechu za pomocą wytrenowanego modelu SVM. |
| `smile_utils.py` | Moduł pomocniczy z funkcjami `find_face()`, `standardize()` oraz `is_smiling()` wykorzystywanymi w detektorze uśmiechu. |
| `Data/` | Zasoby modeli: klasyfikator kaskadowy `haarcascade_frontalface_default.xml` oraz zserializowany model SVM `pl-app_2.0.0-support_vector_machines.pkl`. |
| `Images/` | Obrazy testowe (`smile.jpg`, `nosmile.jpg`) oraz ilustracje używane w notatnikach. |
| `selfies/` | Katalog przeznaczony na zdjęcia zapisywane przez detektor uśmiechu. |

### Przegląd laboratoriów

#### 1. `6.4.1.2` – Raspberry Pi Camera Setup
* **Konfiguracja sprzętowa:** podłączenie modułu kamery V2 (8 MP) taśmą do dedykowanego portu kamery w Raspberry Pi.
* **Testy w powłoce:** wykonywanie zdjęć testowych poleceniem `raspistill` (m.in. parametry `-t`, `-w`, `-h`, `-hf`, `-vf`, `-ifx`, `-o`) i podgląd w notatniku przez `IPython.display.Image`.
* **Przechwytywanie w Pythonie:** inicjalizacja obiektu `PiCamera` (rozdzielczość `256x256`, `framerate=1`), pobranie klatki do `PiRGBArray` w formacie RGB i wyświetlenie za pomocą `matplotlib.pyplot`.
* **Uwaga:** notatnik wymaga fizycznego modułu kamery Raspberry Pi (`picamera`).

#### 2. `6.4.1.3` – Image Processing Change Detection
* **Reprezentacja obrazu:** omówienie macierzy pikseli w skali szarości i przestrzeni RGB, rozdzielczości oraz liczby klatek na sekundę.
* **Modelowanie tła:** funkcje `countdown()` oraz `get_background()` zbierające 10 klatek pustej sceny, konwertujące je do skali szarości (`cv2.COLOR_BGR2GRAY`) i wyznaczające obraz referencyjny jako średnią arytmetyczną.
* **Wykrywanie zmian:** obliczanie bezwzględnej różnicy między bieżącą klatką a tłem i binaryzacja z progiem (`np.absolute(bg - image) > threshold`, domyślnie `threshold = 40`), prezentowane obok siebie w trzech panelach (`Background Reference`, `Current Image`, `Change Detection`).
* **Uwaga:** notatnik jest przeznaczony do uruchomienia na Raspberry Pi z podłączoną kamerą.

#### 3. `6.4.1.4` – Smile Detection
* **Detekcja twarzy:** wczytanie zdjęć testowych (`Images/smile.jpg`, `Images/nosmile.jpg`), konwersja do skali szarości oraz wykrywanie twarzy klasyfikatorem kaskadowym Haara (`cv2.CascadeClassifier`, `scaleFactor=1.1`, `minNeighbors=6`, `minSize=(100, 100)`).
* **Standaryzacja danych:** przycięcie wykrytego obszaru twarzy ze współczynnikami `c1 = 0.2` / `c2 = 0.2`, przeskalowanie do rozmiaru `64x64` px za pomocą `scipy.ndimage.zoom` (`float32`) oraz normalizacja wartości pikseli do zakresu `[0, 1]` (dzielenie przez `255.0`), dopasowująca dane do zbioru treningowego Olivetti Faces.
* **Klasyfikacja SVM i poprawka kompatybilności:** załadowanie modelu `SVC` z pliku `.pkl` (utworzonego w `scikit-learn 0.19.0`) w nowoczesnym środowisku (`scikit-learn 1.8.0`) z zastosowaniem patcha zgodności (mapowanie modułu `sklearn.svm.classes`, uzupełnienie wewnętrznych atrybutów estymatora oraz odwrócenie etykiet klas `classes_ = [1, 0]`).
* **Wyniki na obrazach testowych:** poprawna klasyfikacja obu przypadków (`smile.jpg` → `SMILING.`, `nosmile.jpg` → `NOT SMILING.`).

### Wymagane biblioteki
`opencv-python` (`cv2`), `numpy`, `scipy`, `scikit-learn`, `matplotlib`, `IPython`, `picamera` *(dla części Raspberry Pi)*

---

## EN English Version (EN)

This folder contains Chapter 6 labs from the **IoT Fundamentals: Big Data & Analytics** course, covering Raspberry Pi camera setup, computer vision basics (change detection), and a machine learning pipeline for face and smile detection.

### Folder Contents

| File / Directory | Description |
| :--- | :--- |
| `6.4.1.2 Lab - Install and Test the Raspberry Pi Camera.ipynb` | Hardware setup and testing of the Raspberry Pi Camera V2 module using `raspistill` and the `picamera` Python library. |
| `6.4.1.3 Lab - Image Processing Change Detection.ipynb` | Introduction to digital image matrices and motion/change detection via averaged background subtraction in OpenCV. |
| `6.4.1.4 Lab - Smile Detection.ipynb` | Complete image processing pipeline (Haar Cascade face detection, 64×64 px standardization) and smile classification using a pre-trained SVM model. |
| `smile_utils.py` | Helper module providing `find_face()`, `standardize()`, and `is_smiling()` for the smile detection pipeline. |
| `Data/` | Pre-trained assets: `haarcascade_frontalface_default.xml` and the pickled SVM classifier `pl-app_2.0.0-support_vector_machines.pkl`. |
| `Images/` | Test images (`smile.jpg`, `nosmile.jpg`) and visual assets referenced in the notebooks. |
| `selfies/` | Directory for storing photos captured by the smile detector. |

### Lab Overview

#### 1. `6.4.1.2` – Raspberry Pi Camera Setup
* **Hardware Setup:** connecting the official 8 MP Camera V2 module to the Raspberry Pi camera port.
* **Shell Testing:** capturing test images via `raspistill` (experimenting with flags such as `-t`, `-w`, `-h`, `-hf`, `-vf`, `-ifx`, `-o`) and displaying them with `IPython.display.Image`.
* **Python Capture:** initializing `PiCamera` (`256x256` resolution, `framerate=1`), capturing an RGB frame into `PiRGBArray`, and rendering it with `matplotlib.pyplot`.
* **Note:** requires physical Raspberry Pi hardware with a connected camera module.

#### 2. `6.4.1.3` – Image Processing Change Detection
* **Computer Imaging Basics:** pixel matrices in grayscale and RGB color spaces, image resolution, and video frame rates.
* **Background Modeling:** helper functions `countdown()` and `get_background()` capturing 10 empty-scene frames, converting them to grayscale (`cv2.COLOR_BGR2GRAY`), and averaging them into a reference background.
* **Change Detection:** subtracting the current frame from the background reference and thresholding the absolute difference (`np.absolute(bg - image) > threshold`, default `threshold = 40`), displayed side by side (`Background Reference`, `Current Image`, `Change Detection`).
* **Note:** designed to run on a Raspberry Pi equipped with the PiCamera module.

#### 3. `6.4.1.4` – Smile Detection
* **Face Detection:** loading test images (`Images/smile.jpg`, `Images/nosmile.jpg`), converting to grayscale, and locating faces with OpenCV's Haar Cascade (`cv2.CascadeClassifier`, `scaleFactor=1.1`, `minNeighbors=6`, `minSize=(100, 100)`).
* **Face Standardization:** cropping detected faces using coefficients `c1 = 0.2` / `c2 = 0.2`, resizing to `64x64` px with `scipy.ndimage.zoom` (`float32`), and normalizing pixel intensities to `[0, 1]` by dividing by `255.0` to match the Olivetti Faces training set.
* **SVM Classification & Compatibility Patch:** unpickling the legacy `scikit-learn 0.19.0` `SVC` model in a modern environment (`scikit-learn 1.8.0`) using a compatibility patch (aliasing `sklearn.svm.classes`, populating missing internal estimator attributes, and aligning `classes_ = [1, 0]`).
* **Test Results:** both offline test images were classified accurately (`smile.jpg` → `SMILING.`, `nosmile.jpg` → `NOT SMILING.`).

### Requirements
`opencv-python` (`cv2`), `numpy`, `scipy`, `scikit-learn`, `matplotlib`, `IPython`, `picamera` *(for Raspberry Pi labs)*
