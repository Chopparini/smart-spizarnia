# backend

FastAPI na PC: odbiera zdarzenia z Pi (masa + zdjęcie). Zdjęcia trafiają do `backend/photos/`,
zdarzenia do SQLite `backend/spizarnia.db` (oba poza gitem).

## Uruchomienie

Z katalogu repo:

```bash
sudo apt install -y python3-venv   # jednorazowo
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --port 8000
```

Backend nasłuchuje tylko lokalnie; Pi łączy się przez tunel SSH (patrz `device/README.md`).

Dokumentacja API: http://localhost:8000/docs

## Podgląd danych

```bash
sqlite3 backend/spizarnia.db "SELECT * FROM events"
sqlite3 -header -csv backend/spizarnia.db "SELECT * FROM events" > events.csv   # eksport do CSV
```

## Kopia zapasowa i czyszczenie

Przy zatrzymanym backendzie (baza i `photos/` tworzą się od nowa przy starcie):

```bash
d=backups/$(date +%Y%m%d_%H%M%S) && mkdir -p "$d"
cp -r backend/spizarnia.db backend/photos "$d"/   # sama kopia
mv backend/spizarnia.db backend/photos "$d"/      # kopia + wyczyszczenie
```
