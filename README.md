# Diabetic Foot Ulcer (DFU) Detection

This repo contains:

- `backend/`: minimal Flask API (`/api/health`, `/api/predict`)
- `frontend/`: lightweight React UI (Vite)

## Quick start

Backend:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.
