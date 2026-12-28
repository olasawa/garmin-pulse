# Etap 2 — pusta baza

Zatwierdzony 18 grudnia 2026.

## Co zostało zrobione

- Konfiguracja bazy SQLite w `backend/app/db.py` (`backend/garmin_data.db`) ze schematem trzech tabel:
  - `daily_summaries` (`date`, `steps`, `inactive_seconds`, `synced_at`),
  - `runs` (`activity_id`, `calendar_date`, `name`, `distance_meters`, `duration_seconds`, `avg_heart_rate`, `max_heart_rate`, `synced_at`),
  - `day_context` (`date`, `manual_day_off`, `updated_at`).
- Skrypt inicjalizujący `backend/init_db.py`, który tworzy plik bazy oraz tabele i wypisuje ich listę.

## Test

Skrypt utworzył plik `backend/garmin_data.db`, a w bazie widoczne są tabele `daily_summaries`, `day_context` i `runs`.
