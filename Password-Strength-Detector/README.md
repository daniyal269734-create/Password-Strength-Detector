# Password Strength Detector

A small educational machine-learning project that predicts whether a password is labelled **Weak**, **Medium**, or **Strong** by the supplied training dataset. It includes a Flask web interface and a JSON prediction endpoint.

## Student
- **Name:** Daniyal Arif
- **Registration No.:** 2233113

## GitHub repository
[Open Password Strength Detector on GitHub]()

## Project files
- `app.py` — Flask web application and `/predict` API.
- `features.py` — extracts five numerical features from a password.
- `model.joblib` — trained classification model.
- `train.py` — cleans the training CSV, compares classifiers, evaluates and saves a model.
- `test_app.py` — basic checks for the web application.
- `templates/index.html` — web page.
- `static/style.css` — page styling.
- `password_strength_colab.ipynb` — notebook used for the project workflow.
- `training_results.txt` — recorded training and evaluation results.

## How it works
The project converts each password into five features: total length, uppercase-letter count, lowercase-letter count, digit count and special-character count. The trained model uses these values to predict one of the three dataset categories.

## Setup on Windows
1. Install Python and Git.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
4. Install packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```
5. Start the application:

   ```powershell
   python app.py
   ```
6. Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Run tests

```powershell
python test_app.py
```

## Retrain the model
The training script expects a CSV file with `password` and `strength` columns. The `strength` column must use `0`, `1`, or `2` (Weak, Medium, Strong).

```powershell
python train.py data.csv
```

The dataset is not included because it contains password data. Use a properly authorized, non-sensitive dataset and never upload real user passwords. The training script writes `features.csv` and `model.joblib`.

## Prediction API
Send a `POST` request to `/predict` with JSON such as:

```json
{"password":"Example123!"}
```

The response includes the predicted category, model confidence and extracted feature counts. Inputs must contain 1–256 printable ASCII characters.

## Important limitation
The supplied project notes that dataset labels closely follow password length. The model can therefore learn the dataset's labelling pattern rather than real resistance to guessing or cracking. The recorded test score measures agreement with the dataset labels; it does **not** prove that a password is secure. This project is for learning and demonstration, not professional password security assessment. Do not enter a real or reused password into the demo.
