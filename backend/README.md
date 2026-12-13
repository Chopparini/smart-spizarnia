# backend

FastAPI na PC: odbiera zdarzenia z Pi (masa + zdjęcie). Zdjęcia trafiają do `backend/photos/` (poza gitem).

## Uruchomienie

Z katalogu repo:

```bash
sudo apt install -y python3-venv   # jednorazowo
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

Dokumentacja API: http://localhost:8000/docs
