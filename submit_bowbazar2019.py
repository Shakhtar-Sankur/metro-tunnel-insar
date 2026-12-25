"""Bowbazar 31 Aug 2019 test at 20 m: HyP3 INSAR_ISCE_BURST (5x1 looks), May 2019 - Jan 2020, both orbits,
each date paired with its next 3 dates. Dry run by default; --submit to submit (after 1 Jan 2027 credit reset)."""
import sys, asf_search as asf, hyp3_sdk
BURSTS = ['012_023757_IW2', '048_101894_IW1']
pairs = []
for b in BURSTS:
    r = asf.search(platform='SENTINEL-1', processingLevel='BURST', fullBurstID=b, polarization='VV', start='2019-05-01', end='2020-01-31')
    g = sorted({x.properties['sceneName']: x.properties['startTime'] for x in r}.items(), key=lambda t: t[1])
    names = [n for n, _ in g]
    for i in range(len(names)):
        for j in range(i + 1, min(i + 4, len(names))): pairs.append((b, names[i], names[j]))
    print(b, len(names), 'dates')
print('pairs:', len(pairs))
if '--submit' in sys.argv:
    hy = hyp3_sdk.HyP3()   # uses your Earthdata login (~/.netrc); print('credits', hy.check_credits())
    prep = [hy.prepare_insar_isce_burst_job(a, c, name=f'strovia-tunnel-bowbazar2019-{b}', apply_water_mask=False, looks='5x1') for b, a, c in pairs]
    jobs = hy.submit_prepared_jobs(prep); print('submitted', len(jobs), 'credits after', hy.check_credits())
