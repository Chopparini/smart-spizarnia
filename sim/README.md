# sim

Symulator wagi do pracy na PC, bez Pi. Korzysta z `device/events.py`.

## Uruchomienie

Z katalogu repo:

```bash
python3 -m sim.sim_scale         # zdarzenia (detect_events na symulatorze)
python3 -m sim.sim_scale --raw   # surowe odczyty masy co 0,5 s
python3 -m sim.sim_scale --scenario sim/scenarios/inny.csv
```

Domyślny scenariusz: `scenarios/basic.csv`.

## Scenariusze

CSV w `scenarios/`, kolumny `mass_g,duration_s,note`. Każdy wiersz to masa trzymana
przez podany czas (z szumem ±0,5 g); `note` jest pomijana. Po ostatnim wierszu masa
zostaje na ostatniej wartości.
