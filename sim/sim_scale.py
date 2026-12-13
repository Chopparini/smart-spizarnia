import argparse
import csv
import random
import time
from pathlib import Path

from device.events import detect_events, readings

DEFAULT_SCENARIO = Path(__file__).parent / "scenarios" / "basic.csv"


def load_scenario(path):
    with open(path, newline="", encoding="utf-8") as f:
        return [(float(row["mass_g"]), float(row["duration_s"])) for row in csv.DictReader(f)]


class SimulatedScale:
    """Udaje wagę: odtwarza scenariusz w czasie rzeczywistym, z szumem."""

    def __init__(self, scenario, noise=0.5):
        self.scenario = scenario
        self.noise = noise
        self.offset = 0.0
        self.start = time.monotonic()

    def _mass_now(self):
        t = time.monotonic() - self.start
        for mass, duration in self.scenario:
            if t < duration:
                return mass
            t -= duration
        return self.scenario[-1][0]

    def read(self):
        return self._mass_now() - self.offset + random.uniform(-self.noise, self.noise)

    def tare(self):
        self.offset = self._mass_now()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", default=DEFAULT_SCENARIO)
    parser.add_argument("--raw", action="store_true", help="surowe odczyty zamiast zdarzeń")
    args = parser.parse_args()

    scale = SimulatedScale(load_scenario(args.scenario))
    try:
        if args.raw:
            while True:
                print(f"{scale.read():8.1f} g")
                time.sleep(0.5)
        else:
            for event in detect_events(readings(scale)):
                print(event)
    except KeyboardInterrupt:
        pass
