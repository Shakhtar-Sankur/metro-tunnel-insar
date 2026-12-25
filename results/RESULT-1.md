# Result 1 (25 Dec 2026): blind test at 40 m resolution: NOT DETECTED
- Blind test as fixed in PROTOCOL.md: 0 detections for 31 Aug 2019, 10 May 2022, 14 Oct 2022 (both orbits).
- At Bowbazar (176 pixels within 300 m, coherence 0.98-0.99), 90-day steps were within -2.7 to +1.8 mm: no signal.
- Whole tunnel (18.9 km, 696 pixels within 60 m): ground above the tunnel moved +0.2 to +0.8 mm/yr relative to
  the city 600-1500 m away in 2017-2020, 2020-2023 and 2023-2026 (both orbits): no broad settlement at this scale.
- Reason (post-hoc): the Abanamon products are multilooked to 40 m; damage in a few lanes is averaged away.
- Next: full-resolution (about 5 x 20 m) burst processing with ISCE3/COMPASS/Dolphin (installed). Blocked: ASF burst
  and SLC downloads need an Earthdata login for sentinel1-burst.asf.alaska.edu / datapool.asf.alaska.edu
  (an Earthdata login is needed for those hosts). Alternative: HyP3 burst InSAR at 5x1 looks
  (about 20 m) from 1 Jan 2027, when credits reset and the queue moves.

# Result 2 (25 Dec 2026): same rules at 20 m (Structural Watch Kolkata, 2021-2026, stored pixels only)
- 2022-05-10: 0 detections; at Bowbazar (90 pixels <300 m) steps asc median -0.5 (min -5.3), dsc +0.9 (min -0.2) mm.
- 2022-10-14: 1 isolated pixel 1.1 km east (fails the 3-pixel rule); at Bowbazar asc -1.1 (min -4.7), dsc +0.4 (min -0.9) mm.
- The 2019 event is before the 20 m record; 123 HyP3 jobs (5x1 looks) prepared for 1 Jan 2027 (submit_bowbazar2019.py).
