"""Flask web application for the Password Strength Detector."""
from pathlib import Path
import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request
from features import features

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.joblib"
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 4096

if not MODEL_PATH.exists():
    raise FileNotFoundError("model.joblib is missing. Place the trained model in the project folder.")
model = joblib.load(MODEL_PATH)
LABELS = {0: "Weak", 1: "Medium", 2: "Strong"}

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/predict")
def predict():
    data = request.get_json(silent=True)
    password = data.get("password") if isinstance(data, dict) else None
    if not isinstance(password, str) or not password or len(password) > 256:
        return jsonify(error="Enter a password containing 1 to 256 characters."), 400
    if not (password.isascii() and password.isprintable()):
        return jsonify(error="Use printable English letters, numbers, symbols, or spaces."), 400

    values = features(pd.Series([password]))
    strength = int(model.predict(values)[0])
    confidence = float(model.predict_proba(values)[0].max())
    return jsonify(
        strength=strength,
        label=LABELS[strength],
        confidence=confidence,
        features={key: int(value) for key, value in values.iloc[0].items()},
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
