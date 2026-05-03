# Backend (API)

Minimal Flask API used by the React frontend.

## Endpoints

- `GET /api/health`
- `POST /api/predict` (multipart form field: `image`)

## Run

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

By default it runs on `http://localhost:5000`.

