"""Blind tunnel-settlement test on the Kolkata East-West Metro (see PROTOCOL.md)."""
import os, json, numpy as np, h5py, datetime as dt
from pyproj import Transformer
from shapely.geometry import LineString, Point, MultiLineString
from shapely.ops import linemerge, transform
W = os.environ.get('ABANAMON_WORK', 'abanamon/work')   # MintPy outputs (ascending asc012, descending dsc048)
TC = 0.7
tr = Transformer.from_crs(4326, 32645, always_xy=True)
# tunnel line (underground E-W Metro), from OSM
osm = json.load(open('osm/kolkata_metro.json'))['elements']
segs = []
for w in osm:
    if w['type'] != 'way': continue
    t = w['tags']; nm = t.get('name', '')
    if 'East-West' in nm and t.get('tunnel') == 'yes':
        segs.append(LineString([tr.transform(p['lon'], p['lat']) for p in w['geometry']]))
tun = linemerge(MultiLineString(segs)) if len(segs) > 1 else segs[0]
print('tunnel length (m):', round(tun.length), 'parts:', len(getattr(tun, 'geoms', [tun])))
def load(trk):
    f = h5py.File(f'{W}/{trk}/timeseries_ramp_demErr.h5', 'r')
    a = dict(f.attrs); d = [dt.datetime.strptime(x.decode(), '%Y%m%d') for x in f['date'][:]]
    ts = f['timeseries'][:] * 1000.0                      # mm, line of sight (+ = towards satellite)
    tc = h5py.File(f'{W}/{trk}/temporalCoherence.h5', 'r')['temporalCoherence'][:]
    return a, np.array(d), ts, tc
A = {t: load(t) for t in ('asc012', 'dsc048')}
a = A['asc012'][0]; x0, y0, dx = float(a['X_FIRST']), float(a['Y_FIRST']), float(a['X_STEP'])
H, Wd = A['asc012'][2].shape[1:]
X = x0 + dx * (np.arange(Wd) + 0.5); Y = y0 - dx * (np.arange(H) + 0.5)
XX, YY = np.meshgrid(X, Y)
from shapely import distance as sdist, points
P = points(XX.ravel(), YY.ravel())
dist = sdist(P, tun).reshape(H, Wd)
good = (A['asc012'][3] >= TC) & (A['dsc048'][3] >= TC)
near = good & (dist <= 200); ctrl = good & (dist >= 600) & (dist <= 1500)
print('tunnel pixels', near.sum(), 'control pixels', ctrl.sum())
def step(trk, ev, win=90):
    _, d, ts, _ = A[trk]
    b = (d >= ev - dt.timedelta(days=win)) & (d < ev); af = (d > ev) & (d <= ev + dt.timedelta(days=win))
    if b.sum() < 2 or af.sum() < 2: return None
    s = np.median(ts[af], 0) - np.median(ts[b], 0)
    return s - np.median(s[ctrl])
EV = {'2019-08-31': dt.datetime(2019, 8, 31), '2022-05-10': dt.datetime(2022, 5, 10), '2022-10-14': dt.datetime(2022, 10, 14)}
rng = np.random.default_rng(7)
d0, d1 = dt.datetime(2017, 7, 1), dt.datetime(2026, 8, 1)
rand = []
while len(rand) < 20:
    r = d0 + dt.timedelta(days=int(rng.integers(0, (d1 - d0).days)))
    if all(abs((r - e).days) > 180 for e in EV.values()): rand.append(r)
out = {}
for trk in A:
    null = np.concatenate([step(trk, r)[near] for r in rand if step(trk, r) is not None])
    sig = 1.4826 * np.median(np.abs(null - np.median(null)))
    out[trk] = dict(sigma=float(sig))
    print(trk, 'false-alarm sigma (mm):', round(sig, 2))
from scipy import ndimage
res = {}
for name, ev in EV.items():
    sa, sd = step('asc012', ev), step('dsc048', ev)
    if sa is None or sd is None: print(name, 'not enough dates'); continue
    det = near & (sa < -3 * out['asc012']['sigma']) & (sd < -3 * out['dsc048']['sigma'])
    lab, n = ndimage.label(det, structure=np.ones((3, 3)))
    cl = []
    for k in range(1, n + 1):
        m = lab == k
        if m.sum() < 3: continue
        i, j = np.argwhere(m).mean(0); xc, yc = X[int(round(j))], Y[int(round(i))]
        lon, lat = Transformer.from_crs(32645, 4326, always_xy=True).transform(xc, yc)
        cl.append(dict(px=int(m.sum()), lat=round(lat, 5), lon=round(lon, 5), asc=round(float(np.median(sa[m])), 1), dsc=round(float(np.median(sd[m])), 1)))
    cl.sort(key=lambda c: (c['asc'] + c['dsc']))
    res[name] = cl
    print(name, 'clusters:', len(cl)); [print('   ', c) for c in cl[:6]]
np.savez_compressed('out/grid.npz', dist=dist, good=good, X=X, Y=Y)
json.dump(dict(sigma=out, clusters=res, random_dates=[r.strftime('%Y-%m-%d') for r in rand]), open('out/blind_test.json', 'w'), indent=1)
