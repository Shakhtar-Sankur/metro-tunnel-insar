# Tunnel settlement study: test fixed before looking at results (25 Dec 2026, 05:55 UTC)

Data: Abanamon Kolkata Sentinel-1 time series (MintPy, ramp and DEM-error corrected), ascending track 12
(294 dates, 2017-03-12 to 2026-11-27) and descending track 48 (266 dates, 2017-01-02 to 2026-11-30), 40 m pixels.
Tunnel: OpenStreetMap ways "East-West Metro Corridor (Line-2)" (tunnel=yes) and connected subway ways.

Reported events (press reports): 31 Aug 2019 (aquifer breach, building collapses); about 10-11 May 2022;
14 Oct 2022 (all in Bowbazar, near B.B. Ganguly Street / Durga Pituri Lane / Madan Dutta Lane).

Blind test, decided now:
1. Only pixels with temporal coherence >= 0.7 in BOTH orbits, within 200 m of the underground tunnel line.
2. For each event, step = median displacement in the 90 days after the event minus the 90 days before,
   in each orbit separately, minus the same step for control pixels 600-1500 m from the tunnel.
3. A detection needs: the step to be negative (away from the satellite = sinking) in BOTH orbits, and
   larger in size than 3 robust standard deviations of the steps of all tunnel pixels for a random set of
   20 non-event dates (the false-alarm level), and at least 3 neighbouring pixels.
4. The test passes only if the strongest 2019 detection lies within 300 m of Bowbazar
   (B.B. Ganguly Street between College Street and Sealdah, about 22.566 N, 88.362-88.367 E).
5. Whatever the outcome, it is reported.
