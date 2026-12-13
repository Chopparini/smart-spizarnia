import io
import time

from libcamera import controls
from picamera2 import Picamera2

RESOLUTION = (1536, 864)
LENS_POSITION = 2.5  # dioptrie = 1 / odległość w m (~30 cm)


class Camera:
    """Pi Camera Module 3, uruchamiana raz i trzymana w gotowości."""

    def __init__(self):
        self.cam = Picamera2()
        self.cam.configure(self.cam.create_still_configuration(
            main={"size": RESOLUTION}))
        self.cam.set_controls(
            {"AfMode": controls.AfModeEnum.Manual, "LensPosition": LENS_POSITION})
        self.cam.start()
        time.sleep(2)  # ustalenie ekspozycji i balansu bieli

    def capture_jpeg(self):
        buf = io.BytesIO()
        self.cam.capture_file(buf, format="jpeg")
        return buf.getvalue()

    def close(self):
        self.cam.close()


if __name__ == "__main__":
    cam = Camera()
    with open("test_cam.jpg", "wb") as f:
        f.write(cam.capture_jpeg())
    cam.close()
