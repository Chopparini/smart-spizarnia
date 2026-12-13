# device

Kod uruchamiany na Raspberry Pi Zero 2 WH (`spizarnia.local`).

## Połączenie z Pi

Z terminala WSL:

```bash
ssh paula@spizarnia.local
```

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

```bash
cd ~/smart-spizarnia && git pull
```
