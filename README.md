# Metro tunnel settlement from satellite radar: Kolkata East-West Metro (Bowbazar)

In August 2019, and again in May and October 2022, tunnelling for Kolkata's East-West Metro under Bowbazar was followed by
ground subsidence and damaged buildings. Can free Sentinel-1 satellite radar see such events?

The test was **fixed in writing before looking at the results** (`PROTOCOL.md`). It sets the pixels, the 90-day before/after
steps, the control area, the false-alarm level, the 3-neighbour rule, and the condition that the 2019 detection must fall
within 300 m of Bowbazar. Whatever came out would be reported.

## Results (`results/RESULT-1.md`, `results/RESULT-3.md`)

| data | outcome |
|---|---|
| 40 m resolution, 2017–2026, both orbits (MintPy) | **not detected** for any of the three events. At Bowbazar (176 coherent pixels), 90-day steps were within −2.7 to +1.8 mm |
| whole 18.9 km tunnel, 2017–2026 | no broad settlement: ground above the tunnel moved +0.2 to +0.8 mm/yr relative to the city 0.6–1.5 km away |
| 20 m resolution, 2021–2026 | 2022 events not detected. One isolated pixel 1.1 km away fails the 3-pixel rule |
| 20 m resolution, May 2019 – January 2020, both orbits (123 interferograms) | the **31 August 2019 collapse: not detected**. 1,476 of 1,478 pixels at Bowbazar were usable; the lowest 90-day steps were −2.7 and −3.4 mm, where −6.8 and −4.6 mm were needed. A later look for lost coherence found no sign of it either |

**Reading:** the damage was sudden and confined to a few lanes. Free Sentinel-1 radar, at 20–40 m and usually every 12 days, did not show
any of the three events. Seeing one this small would need finer radar (1–3 m) or instruments on the ground. The 2019 record is too short
for the protocol's random-date noise level, so that one rule was replaced, in writing, before the data were opened
(`results/ADDENDUM-2019.md`). A negative result reported under a pre-registered rule is still a result: it sets the resolution needed for
tunnel monitoring in dense old cities.

## Files
`analyze.py` (the blind test), `test20m.py` (the same rules on 20 m data), `submit_bowbazar2019.py`, `test2019.py` and `coherence2019.py` (the 2019 event at 20 m), `explore*.py` (diagnostics),
`osm/` (tunnel lines from OpenStreetMap, © OpenStreetMap contributors, ODbL), `results/`.
Inputs: MintPy time series (set `ABANAMON_WORK`) and Structural Watch strips (set `SW_RESULTS`).

## Licence
MIT (code). OpenStreetMap data: ODbL.
