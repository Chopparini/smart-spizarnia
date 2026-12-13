import time
from collections import deque
from datetime import datetime

INTERVAL = 0.1       # s między odczytami
STABLE_SAMPLES = 10  # ~1 s
STABLE_TOL = 3.0     # g, max rozrzut w oknie, żeby uznać masę za stabilną
THRESHOLD = 10.0     # g, min. zmiana uznana za zdarzenie


def readings(scale):
    while True:
        yield scale.read()
        time.sleep(INTERVAL)


def detect_events(masses):
    window = deque(maxlen=STABLE_SAMPLES)
    baseline = None
    for mass in masses:
        window.append(mass)
        if len(window) < STABLE_SAMPLES or max(window) - min(window) > STABLE_TOL:
            continue
        stable = sum(window) / len(window)
        if baseline is not None and abs(stable - baseline) >= THRESHOLD:
            yield {
                "time": datetime.now().isoformat(timespec="seconds"),
                "before": round(baseline, 1),
                "after": round(stable, 1),
                "delta": round(stable - baseline, 1),
            }
        baseline = stable  # przy braku zdarzenia wchłania też drobny dryf


if __name__ == "__main__":
    from scale import Scale  # tutaj, żeby sim/ mógł importować ten moduł bez smbus2

    try:
        for event in detect_events(readings(Scale())):
            print(event)
    except KeyboardInterrupt:
        pass
