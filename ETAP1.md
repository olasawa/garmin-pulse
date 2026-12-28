# Etap 1 — szkielet i sekrety

Zatwierdzony 13 grudnia 2026.

## Co zostało zrobione

- FastAPI w `backend/app/main.py`: `GET /health` zwraca `{"status":"ok"}`.
- Zależności w `requirements.txt`, zainstalowane w `.venv`: FastAPI 0.168.0, Uvicorn 0.56.0, python-dotenv 1.2.4.
- `.env.example` z pustymi polami `GARMIN_API_KEY` i `BACKUP_DIR`.
- `.gitignore` pomija `.env`, pliki `.db` i `.venv`.

## Test

Serwer na `http://127.0.0.1:8000/health` zwrócił `200` i `{"status":"ok"}`.

Wpisy `404` w logu (`/`, `/favicon.ico`, `/json/version`) pochodzą z przeglądarki, nie z testu tego etapu. Aplikacja na razie obsługuje tylko `/health`.
