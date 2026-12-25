import os, numpy as np, h5py, datetime as dt
from pyproj import Transformer
W = os.environ.get('ABANAMON_WORK', 'abanamon/work')
g=np.load('out/grid.npz'); X,Y,dist=g['X'],g['Y'],g['dist']
tr=Transformer.from_crs(4326,32645,always_xy=True)
bx,by=tr.transform(88.3645,22.5665)   # Bowbazar, B.B. Ganguly St east of College St
XX,YY=np.meshgrid(X,Y); R=np.hypot(XX-bx,YY-by)
for trk in ('asc012','dsc048'):
    f=h5py.File(f'{W}/{trk}/timeseries_ramp_demErr.h5','r'); d=np.array([dt.datetime.strptime(x.decode(),'%Y%m%d') for x in f['date'][:]])
    ts=f['timeseries'][:]*1000; tc=h5py.File(f'{W}/{trk}/temporalCoherence.h5','r')['temporalCoherence'][:]
    m3=R<=300; print(trk,'pixels within 300 m:',m3.sum(),'coherence>=0.7:',(m3&(tc>=.7)).sum(),'>=0.5:',(m3&(tc>=.5)).sum(),'median coh %.2f'%np.median(tc[m3]))
    # dates around 2019 event
    near=[x.strftime('%Y-%m-%d') for x in d if dt.datetime(2019,7,15)<=x<=dt.datetime(2019,10,15)]
    print('  dates Jul-Oct 2019:',near)
    ctrl=(R>800)&(R<2000)&(tc>=.7)
    for ev in (dt.datetime(2019,8,31),dt.datetime(2022,5,10),dt.datetime(2022,10,14)):
        b=(d>=ev-dt.timedelta(days=90))&(d<ev); a=(d>ev)&(d<=ev+dt.timedelta(days=90))
        s=np.median(ts[a],0)-np.median(ts[b],0); s=s-np.median(s[ctrl])
        for thr in (.7,.5,.3):
            m=m3&(tc>=thr)
            if m.sum(): print('   ',ev.date(),'coh>=%.1f'%thr,'n',m.sum(),'step median %+.1f mm, min %+.1f'%(np.median(s[m]),s[m].min()))
