import numpy as np
from build import left,right,fans,supply,leds
def read(n):
 return np.fromfile(n+'.stl',dtype=[('n','<3f4'),('pts','<f4',(3,3)),('attr','<u2')],offset=84)['pts'].astype(float)
def clear(t,axis,s,e,px,py):
 ids=[i for i in [0,1,2] if i!=axis]
 active=t[(t[:,:,axis].min(axis=1)<=e)&(t[:,:,axis].max(axis=1)>=s)]
 a=active[:,:,ids]-[px,py]
 z=np.roll(a,1,axis=1)
 k=a[:,:,0]*z[:,:,1]-a[:,:,1]*z[:,:,0]
 assert not np.any((k.min(axis=1)>0)|(k.max(axis=1)<0)),(axis,px,py)
t=read('Podstawa')
assert np.allclose(np.ptp(t,axis=(0,1)),[248,260,42.2],atol=.01)
for xc in (128,137):
 for dx in (-2.73,.01,2.73):
  for dz in (3.43,5.01,6.37):clear(t,1,169,177,xc+dx,dz)
for x in (176.02,189,201.98):
 for z in (6.02,15,42):clear(t,1,150,154,x,z)
print('STL Shelly, mostki i przepust OK')
for side,g,w,z in [(-1,left,8,15),(-1,supply,10,11),(1,right,10,13),(1,fans,8,11)]:
 for i,y in g:
  x=(-23.5 if i==18 else -25) if side==-1 else (206 if i==12 else 203.5)
  for dx in [-2.73,.01,2.73]:
   for dz in [6.02,7.53,8.98]:clear(t,1,150-y-3.1,150-y+3.1,x+dx,dz)
  x0=-34.5 if side==-1 else 210.5
  for dy in [-w/2+.03,.02,w/2-.03]:
   for dz in [z+.03,19.01,22.97]:clear(t,0,x0,x0+5,150-y+dy,dz)
print('STL 17 tuneli 5.5 x 3 oraz 17 wyjsc OK')
for n in ['Pokrywa','Pokrywa_gladka','Korpus']:
 t=read(n)
 assert np.allclose(np.ptp(t,axis=(0,1)),[248,224,23],atol=.01)
 for i,x,y in leds:
  r=np.linalg.norm(t[:,:,:2]-[x,y],axis=2)
  assert r.min()>3.199 and (abs(r-3.2)<.001).all(axis=1).sum()>100
  for dx,dy in [(0,0),(-3.17,.01),(3.17,.02),(.01,-3.17),(.02,3.17)]:clear(t,2,-1,25,x+dx,y+dy)
 print(n,'STL 2 x RPM 6.4 mm OK')
