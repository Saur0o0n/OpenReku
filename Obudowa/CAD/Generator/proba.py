from finish import mesh,V,Part
from build import H
def line(p,q,w=7):
    dx=q[0]-p[0]
    dy=p[1]-q[1]
    d=(dx**2+dy**2)**.5
    k=V(-dy*w/(2*d),dx*w/(2*d),0)
    a=V(p[0],150-p[1],0)
    b=V(q[0],150-q[1],0)
    return Part.Face(Part.makePolygon([a-k,a+k,b+k,b-k,a-k])).extrude(V(0,0,1.8))
s=line(H[0],H[1])
for i,j in [(1,3),(3,2),(2,0),(0,3)]:s=s.fuse(line(H[i],H[j]))
for x,y in H:
    p=V(x,150-y,0)
    s=s.fuse(Part.makeCylinder(5,1.8,p)).fuse(Part.makeCylinder(3.5,9.8,p)).cut(Part.makeCylinder(1.25,10,p+V(0,0,1.3)))
s=s.removeSplitter()
assert s.isValid() and len(s.Solids)==1
mesh(s,'Proba_M3')
print(s.Volume, s.BoundBox)
