"""Same blind test (PROTOCOL.md rules) on the 20 m Structural Watch Kolkata series, 2022 events only, stored pixels only."""
import os, numpy as np, json, datetime as dt
from pyproj import Transformer
from shapely.geometry import LineString, MultiLineString
from shapely.ops import linemerge
from shapely import points, distance
R = os.environ.get('SW_RESULTS', 'structural-watch/results')
osm=json.load(open('osm/kolkata_metro.json'))['elements']
EV={'2022-05-10':dt.datetime(2022,5,10),'2022-10-14':dt.datetime(2022,10,14)}
res={}
D={}
for s in ('kolkata-asc','kolkata-dsc'):
    a=json.load(open(f'{R}/{s}/attrs.json')); z=np.load(f'{R}/{s}/ts_near_structures.npz'); F=np.load(f'{R}/{s}/fields.npz')
    d=np.array([dt.datetime.strptime(x,'%Y%m%d') for x in json.load(open(f'{R}/{s}/dates.json'))])
    H,W=z['shape']; ep=int(a['EPSG']); tr=Transformer.from_crs(4326,ep,always_xy=True)
    tun=linemerge(MultiLineString([LineString([tr.transform(p['lon'],p['lat']) for p in w['geometry']]) for w in osm if w['type']=='way' and 'East-West' in w['tags'].get('name','') and w['tags'].get('tunnel')=='yes']))
    idx=z['idx']; r,c=np.divmod(idx,W); px=float(a['X_FIRST'])+float(a['X_STEP'])*(c+.5); py=float(a['Y_FIRST'])+float(a['Y_STEP'])*(r+.5)
    dist=distance(points(px,py),tun); tc=F['temporal_coherence'].ravel()[idx]
    D[s]=dict(d=d,ts=z['ts_mm'],dist=dist,tc=tc,px=px,py=py,ep=ep,idx=idx)
common=np.intersect1d(D['kolkata-asc']['idx'],D['kolkata-dsc']['idx'])
for s in D:
    o=np.searchsorted(D[s]['idx'],common); 
    for k in ('ts',): D[s][k]=D[s][k][:,o]
    for k in ('dist','tc','px','py'): D[s][k]=D[s][k][o]
good=(D['kolkata-asc']['tc']>=.7)&(D['kolkata-dsc']['tc']>=.7)
dist=D['kolkata-asc']['dist']; near=good&(dist<=200); ctrl=good&(dist>=600)&(dist<=1500)
print('pixels: tunnel',near.sum(),'control',ctrl.sum())
def step(s,ev,win=90):
    d,ts=D[s]['d'],D[s]['ts']; b=(d>=ev-dt.timedelta(days=win))&(d<ev); af=(d>ev)&(d<=ev+dt.timedelta(days=win))
    if b.sum()<2 or af.sum()<2: return None
    x=np.median(ts[af],0)-np.median(ts[b],0); return x-np.median(x[ctrl])
rng=np.random.default_rng(7); rand=[]
while len(rand)<20:
    r=dt.datetime(2021,10,1)+dt.timedelta(days=int(rng.integers(0,(dt.datetime(2026,8,1)-dt.datetime(2021,10,1)).days)))
    if all(abs((r-e).days)>180 for e in EV.values()): rand.append(r)
sig={s:1.4826*np.median(np.abs((n:=np.concatenate([step(s,r)[near] for r in rand]))-np.median(n))) for s in D}
print('false-alarm sigma (mm):',{k:round(v,2) for k,v in sig.items()})
tr=Transformer.from_crs(D['kolkata-asc']['ep'],4326,always_xy=True)
bx,by=Transformer.from_crs(4326,D['kolkata-asc']['ep'],always_xy=True).transform(88.3645,22.5665)
Rb=np.hypot(D['kolkata-asc']['px']-bx,D['kolkata-asc']['py']-by)
for nm,ev in EV.items():
    sa,sd=step('kolkata-asc',ev),step('kolkata-dsc',ev)
    det=near&(sa<-3*sig['kolkata-asc'])&(sd<-3*sig['kolkata-dsc'])
    m=near&(Rb<300)
    print(nm,'detections (single pixels, both orbits):',det.sum(),'| at Bowbazar (<300 m, n=%d) steps asc median %+.1f min %+.1f, dsc median %+.1f min %+.1f'%(m.sum(),np.median(sa[m]),sa[m].min(),np.median(sd[m]),sd[m].min()))
    for i in np.flatnonzero(det)[:8]:
        lon,lat=tr.transform(D['kolkata-asc']['px'][i],D['kolkata-asc']['py'][i]); print('    %.5f,%.5f asc %+.1f dsc %+.1f  %.0f m from Bowbazar point'%(lat,lon,sa[i],sd[i],Rb[i]))
