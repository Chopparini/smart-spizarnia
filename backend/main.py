from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, File, Form, UploadFile

from backend.db import save_event

PHOTOS_DIR = Path(__file__).parent / "photos"
PHOTOS_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Smart spiżarnia")


@app.post("/events")
async def receive_event(
    time: Annotated[str, Form()],
    before: Annotated[float, Form()],
    after: Annotated[float, Form()],
    delta: Annotated[float, Form()],
    photo: Annotated[UploadFile, File()],
):
    name = time.replace(":", "-") + ".jpg"
    (PHOTOS_DIR / name).write_bytes(await photo.read())
    save_event(time, before, after, delta, name)
    print(f"[{time}] {delta:+.1f} g ({before:.1f} → {after:.1f}), zdjęcie: {name}")
    return {"status": "ok", "photo": name}
