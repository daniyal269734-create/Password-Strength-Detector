# Frontend update notes

Only these frontend files were redesigned:
- `templates/index.html`
- `static/style.css`

The Flask backend (`app.py`), feature extraction (`features.py`), trained model (`model.joblib`), training code, tests, and dependencies were retained from the supplied project archive.

The live character checklist is a browser-side visual guide. It does not produce the ML prediction. The prediction still comes from the existing Flask `/predict` endpoint after the user selects the button.
