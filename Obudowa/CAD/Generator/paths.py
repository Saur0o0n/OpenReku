import re,math,collections
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
s=Path('out/plate_1.gcode').read_text()
assert '; total filament change = 1' in s
l=s.split('SET_PRINT_STATS_INFO CURRENT_LAYER=1\n')[1].split('SET_PRINT_STATS_INFO CURRENT_LAYER=2\n')[0]
assert 'T0\n' in l
x=y=0
ink=True
pts=[]
tower=[]
on=False
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="2480" height="2240" viewBox="11 7 248 224"><rect x="11" y="7" width="248" height="224" rx="9" fill="#f3f5f7"/><g stroke="#192c3c" stroke-linecap="round">']
width=.42
for line in l.splitlines():
 if line.startswith(';WIDTH:'):width=float(line.split(':')[1])
 if line.startswith('; CP TOOLCHANGE START'):ink=False
 if line.startswith('; WIPE_TOWER_START'):on=True
 if line.startswith('; WIPE_TOWER_END'):on=False
 if not line.startswith(('G1 ','G0 ')):continue
 v={p:float(n) for p,n in re.findall(r'([XYE])(-?[0-9.]+)',line)}
 a,b=v.get('X',x),v.get('Y',y)
 if v.get('E',0)>0 and (a,b)!=(x,y):
  if on:tower.extend([(a,b),(x,y)])
  elif ink:
   pts.append(((a+x)/2,(b+y)/2))
   svg.append(f'<path d="M{x} {y}L{a} {b}" stroke-width="{width}"/>')
 x,y=a,b
svg.append('</g></svg>')
Path('Sciezki.svg').write_text(''.join(svg))
print('Tower bounds',np.min(tower,axis=0),np.max(tower,axis=0))
assert np.min(tower,axis=0)[1]>232 and np.max(tower,axis=0)[1]<269.7
p=np.array(pts)-[44.5,65]
t=np.fromfile('Napisy.stl',dtype=[('n','<3f4'),('pts','<f4',(3,3)),('attr','<u2')],offset=84)['pts']
v,ids=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
ids=ids.reshape(-1,3)
g=coo_matrix((np.ones(ids.size),(ids.ravel(),np.roll(ids,1,1).ravel())),shape=(len(v),len(v)))
n,groups=connected_components(g,directed=False)
print('Glyph pieces',n)
missing=[]
for i in range(n):
 part=v[groups==i,:2]
 mi,ma=part.min(0),part.max(0)
 if not np.any(((p>mi)&(p<ma)).all(axis=1)):missing.append((mi,ma))
print('Missing',len(missing),missing[:10])
