import os, numpy as np, h5py, datetime as dt
W = os.environ.get('ABANAMON_WORK', 'abanamon/work'); g=np.load('out/grid.npz'); dist=g['dist']; good=g['good']
near=good&(dist<=60); mid=good&(dist>60)&(dist<=200); ctrl=good&(dist>=600)&(dist<=1500)
for trk in ('asc012','dsc048'):
    f=h5py.File(f'{W}/{trk}/timeseries_ramp_demErr.h5','r'); d=np.array([dt.datetime.strptime(x.decode(),'%Y%m%d') for x in f['date'][:]]); ts=f['timeseries'][:]*1000
    yrs=np.array([(x-d[0]).days/365.25 for x in d])
    for a,b in ((2017,2020),(2020.5,2023),(2023,2027)):
        m=(np.array([x.year+x.timetuple().tm_yday/366 for x in d])>=a)&(np.array([x.year+x.timetuple().tm_yday/366 for x in d])<b)
        A=np.vstack([yrs[m],np.ones(m.sum())]).T; c=np.linalg.lstsq(A,ts[m].reshape(m.sum(),-1),rcond=None)[0][0].reshape(dist.shape)
        print(trk,f'{a}-{b}','rate within 60 m of tunnel minus control: %+.2f mm/yr (n=%d), 60-200 m: %+.2f'%(np.median(c[near])-np.median(c[ctrl]),near.sum(),np.median(c[mid])-np.median(c[ctrl])))
