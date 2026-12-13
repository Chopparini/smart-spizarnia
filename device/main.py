import os
from pathlib import Path

import requests
from dotenv import load_dotenv

from camera import Camera
from events import detect_events, readings
from scale import Scale

load_dotenv(Path(__file__).parent / ".env")
BACKEND_URL = os.environ["BACKEND_URL"]


def send_event(event, photo):
    files = {"photo": ("photo.jpg", photo, "image/jpeg")}
    r = requests.post(BACKEND_URL, data=event, files=files, timeout=10)
    r.raise_for_status()


def main():
    scale = Scale()
    camera = Camera()
    print(f"Start, masa: {scale.read():.1f} g")
    try:
        for event in detect_events(readings(scale)):
            print(event)
            try:
                send_event(event, camera.capture_jpeg())
            except requests.RequestException as e:
                print("Błąd wysyłki:", e)
    except KeyboardInterrupt:
        pass
    finally:
        camera.close()


if __name__ == "__main__":
    main()
