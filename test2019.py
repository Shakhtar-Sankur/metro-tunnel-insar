"""31 August 2019 test at 20 m: PROTOCOL.md rules with results/ADDENDUM-2019.md. Inputs: MintPy series of the 123 HyP3 burst pairs."""
import os
T=os.environ.get("BOW2019","bow2019")   # folder with bow-asc-ts.h5, bow-asc-tc.h5, bow-dsc-ts.h5, bow-dsc-tc.h5
import json,numpy as np,h5py,datetime as dt; from pyproj import Transformer; from shapely.geometry import LineString,MultiLineString; from shapely.ops import linemerge; from shapely import points,distance; from scipy import ndimage
osm=json.load(open('osm/kolkata_metro.json'))['elements']; tr=Transformer.from_crs(4326,32645,always_xy=True); seg=[LineString([tr.transform(p['lon'],p['lat']) for p in w['geometry']]) for w in osm if w['type']=='way' and 'East-West' in w['tags'].get('name','') and w['tags'].get('tunnel')=='yes']; tun=linemerge(MultiLineString(seg)); A={}
for k in('bow-asc','bow-dsc'):
    f=h5py.File(f'{T}/{k}-ts.h5'); a=dict(f.attrs); A[k]=(a,np.array([dt.datetime.strptime(x.decode(),'%Y%m%d') for x in f['date'][:]]),f['timeseries'][:]*1000,h5py.File(f'{T}/{k}-tc.h5')['temporalCoherence'][:]); print(k,A[k][2].shape,a['X_FIRST'],a['Y_FIRST'],a['X_STEP'],a.get('EPSG'),A[k][1][0].date(),A[k][1][-1].date(),'median coherence %.2f'%np.nanmedian(A[k][3]))
a=A['bow-asc'][0]; b=A['bow-dsc'][0]; assert all(float(a[q])==float(b[q]) for q in('X_FIRST','Y_FIRST','X_STEP')); H,W=A['bow-asc'][2].shape[1:]; assert A['bow-dsc'][2].shape[1:]==(H,W)
X=float(a['X_FIRST'])+float(a['X_STEP'])*(np.arange(W)+.5); Y=float(a['Y_FIRST'])+float(a['Y_STEP'])*(np.arange(H)+.5); XX,YY=np.meshgrid(X,Y); dist=distance(points(XX.ravel(),YY.ravel()),tun).reshape(H,W)
good=(A['bow-asc'][3]>=.7)&(A['bow-dsc'][3]>=.7); near=good&(dist<=200); ctrl=good&(dist>=600)&(dist<=1500); ev=dt.datetime(2019,8,31); S={};sg={}
for k,(_,d,ts,_c) in A.items():
    be=(d>=ev-dt.timedelta(90))&(d<ev); af=(d>ev)&(d<=ev+dt.timedelta(90)); s=np.median(ts[af],0)-np.median(ts[be],0); s=s-np.median(s[ctrl]); S[k]=s; sg[k]=1.4826*np.median(abs(s[ctrl]-np.median(s[ctrl]))); print(k,'dates before/after',be.sum(),af.sum(),'noise level %.2f mm'%sg[k])
sa,sd=S['bow-asc'],S['bow-dsc']; det=near&(sa<-3*sg['bow-asc'])&(sd<-3*sg['bow-dsc']); lab,n=ndimage.label(det,structure=np.ones((3,3))); bx=[tr.transform(x,22.566) for x in(88.362,88.367)]; Rb=distance(points(XX.ravel(),YY.ravel()),LineString(bx)).reshape(H,W); inv=Transformer.from_crs(32645,4326,always_xy=True); cl=[]
for k in range(1,n+1):
    m=lab==k
    if m.sum()>=3: i,j=np.argwhere(m).mean(0); lo,la=inv.transform(X[int(round(j))],Y[int(round(i))]); cl.append(dict(px=int(m.sum()),lat=round(la,5),lon=round(lo,5),asc=round(float(np.median(sa[m])),1),dsc=round(float(np.median(sd[m])),1),to_bowbazar_m=round(float(Rb[m].min()))))
cl.sort(key=lambda c:c['asc']+c['dsc']); print('pixels tunnel',near.sum(),'control',ctrl.sum(),'| single-pixel detections',det.sum(),'| clusters',len(cl)); [print('  ',c) for c in cl[:10]]; print('RESULT:', 'PASS' if cl and cl[0]['to_bowbazar_m']<=300 else 'NOT DETECTED')
m=good&(Rb<=300); print('Bowbazar pixels',m.sum(),'of',(Rb<=300).sum(),'asc median %.1f min %.1f p5 %.1f | dsc median %.1f min %.1f p5 %.1f'%(np.median(sa[m]),sa[m].min(),np.percentile(sa[m],5),np.median(sd[m]),sd[m].min(),np.percentile(sd[m],5)))
q=(Rb<=300)&~good; print('Bowbazar pixels lost to low coherence',q.sum(),'| same share, control ring %.2f vs Bowbazar %.2f'%(1-good[(dist>=600)&(dist<=1500)].mean(),1-good[Rb<=300].mean()))
both=(sa+sd)/2; o=np.argsort(np.where(m,both,9e9).ravel())[:8]
for i in o: r,c=divmod(i,W); lo,la=inv.transform(X[c],Y[r]); print('   lowest at Bowbazar %.5f %.5f asc %.1f dsc %.1f'%(la,lo,sa[r,c],sd[r,c]))
json.dump(dict(sigma={k:float(v) for k,v in sg.items()},clusters=cl,near=int(near.sum()),ctrl=int(ctrl.sum())),open('results/blind2019.json','w'))
