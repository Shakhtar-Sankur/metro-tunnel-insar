# exploratory, after the blind test: did the ground lose coherence across 31 Aug 2019 (collapse, demolition)?
import glob,re,numpy as np,datetime as dt,rasterio,json; from scipy import ndimage; exec(open('test2019.py').read().split("cl.sort")[0].replace("print(","(lambda *a:None)(")); ev=dt.datetime(2019,8,31); Z={}
for k in('bow-asc','bow-dsc'):
    S=[];N=[]
    for f in sorted(glob.glob(f'{T}/clip/{k}/*/*_corr.tif')):
        a_,b_=[dt.datetime.strptime(x,'%Y%m%d') for x in re.findall(r'_(20\d{6})',f.split('/')[-1])[:2]]; c=rasterio.open(f).read(1)[:H,:W]; sp=(b_-a_).days; (S if a_<ev<b_ else N).append((sp,c))
    sp=sorted({s for s,_ in S}&{s for s,_ in N}); d=np.mean([np.mean([c for s,c in S if s==q],0)-np.mean([c for s,c in N if s==q],0) for q in sp],0); d=d-np.median(d[ctrl]); sg_=1.4826*np.median(abs(d[ctrl])); Z[k]=d/sg_; print(k,'pairs across',len(S),'others',len(N),'spans',sp,'noise %.3f'%sg_,'| Bowbazar median z %.2f min %.2f'%(np.median(Z[k][Rb<=300]),Z[k][Rb<=300].min()))
m=(dist<=1500)&(Z['bow-asc']<-3)&(Z['bow-dsc']<-3); lab,n=ndimage.label(m,structure=np.ones((3,3))); o=[]
for q in range(1,n+1):
    w=lab==q
    if w.sum()>=3: i,j=np.argwhere(w).mean(0); lo,la=inv.transform(X[int(round(j))],Y[int(round(i))]); o.append((int(w.sum()),round(la,5),round(lo,5),round(float(Z['bow-asc'][w].mean()),1),round(float(Z['bow-dsc'][w].mean()),1),round(float(Rb[w].min())),round(float(dist[w].min()))))
print('clusters with loss in both orbits within 1.5 km of tunnel:',len(o)); [print('  px,lat,lon,zA,zD,m to Bowbazar,m to tunnel',x) for x in sorted(o,key=lambda x:x[5])[:12]]
q=np.minimum(-Z['bow-asc'],-Z['bow-dsc']); f=np.where(dist<=1500,q,-9); print('share of ring pixels with both below -2: %.4f ; Bowbazar %.4f'%(((Z['bow-asc']<-2)&(Z['bow-dsc']<-2))[ctrl].mean(),((Z['bow-asc']<-2)&(Z['bow-dsc']<-2))[Rb<=300].mean()))
