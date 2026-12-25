# Metro tunnel settlement from satellite radar: Kolkata East-West Metro (Bowbazar)

In August 2019, and again in May and October 2022, tunnelling for Kolkata's East-West Metro under Bowbazar was followed by
ground subsidence and damaged buildings. Can free Sentinel-1 satellite radar see such events?

The test was **fixed in writing before looking at the results** (`PROTOCOL.md`). It sets the pixels, the 90-day before/after
steps, the control area, the false-alarm level, the 3-neighbour rule, and the condition that the 2019 detection must fall
within 300 m of Bowbazar. Whatever came out would be reported.

## Results (`results/RESULT-1.md`)

| data | outcome |
|---|---|
| 40 m resolution, 2017–2026, both orbits (MintPy) | **not detected** for any of the three events. At Bowbazar (176 coherent pixels), 90-day steps were within −2.7 to +1.8 mm |
| whole 18.9 km tunnel, 2017–2026 | no broad settlement: ground above the tunnel moved +0.2 to +0.8 mm/yr relative to the city 0.6–1.5 km away |
| 20 m resolution, 2021–2026 | 2022 events not detected. One isolated pixel 1.1 km away fails the 3-pixel rule |

**Reading:** the damage was confined to a few lanes, and multilooked pixels of 20–40 m average it away. The next test uses
full-resolution (about 5 × 20 m) burst interferometry; `submit_bowbazar2019.py` prepares the 123 HyP3 jobs for the 2019 event.
A negative result reported under a pre-registered rule is still a result: it sets the resolution needed for
tunnel monitoring in dense old cities.

## Files
`analyze.py` (the blind test), `test20m.py` (the same rules on 20 m data), `explore*.py` (diagnostics),
`osm/` (tunnel lines from OpenStreetMap, © OpenStreetMap contributors, ODbL), `results/`.
Inputs: MintPy time series (set `ABANAMON_WORK`) and Structural Watch strips (set `SW_RESULTS`).

## Licence
MIT (code). OpenStreetMap data: ODbL.
