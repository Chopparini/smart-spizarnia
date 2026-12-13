# device

Kod uruchamiany na Raspberry Pi Zero 2 WH (`spizarnia.local`).

## Połączenie z Pi

Z terminala WSL:

```bash
ssh -R 8000:localhost:8000 paula@spizarnia.local
```

`-R` tworzy tunel: `localhost:8000` na Pi prowadzi do backendu w WSL. Działa, dopóki trwa sesja SSH.

Wyłączanie: `sudo shutdown now`.

## Test kamery

Na Pi:

```bash
rpicam-hello --list-cameras   # powinna być imx708
rpicam-still -n -o test.jpg
```

Na PC (WSL, w katalogu repo):

```bash
scp paula@spizarnia.local:test.jpg docs/
```

## Kod na Pi

Pierwsze pobranie (tylko `device/`, bez reszty repo):

```bash
cd ~
git clone --filter=blob:none --sparse https://github.com/Chopparini/smart-spizarnia.git smart-spizarnia
cd smart-spizarnia
git sparse-checkout set device
sudo apt install -y python3-smbus2 python3-requests python3-dotenv
cp device/.env.example device/.env
```

Aktualizacja i uruchomienie (backend na PC musi działać, sesja SSH z tunelem):

```bash
cd ~/smart-spizarnia && git pull
python3 device/main.py      # waga + kamera + wysyłka do backendu
python3 device/events.py    # same zdarzenia wagi, bez kamery i backendu
```

## Waga

```bash
python3 device/scale.py          # ciągły odczyt masy
python3 device/scale.py --tare   # zerowanie, deska musi być pusta
```

Przy dziwnych odczytach (np. masa maleje po położeniu przedmiotu): restart Pi z odłączeniem zasilania.
