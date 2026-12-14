import FreeCAD as A,Part,math,json
from build import H,L,left,right,posts,rail,lip,top
V=A.Vector
b=Part.read("Podstawa.step")
l=Part.read("Pokrywa.step")
assert all(o.isValid() and len(o.Solids)==1 for o in (b,l))
def cyl(s,x,y,d,z0,z1):
    for f in s.Faces:
        a=f.Surface
        if not isinstance(a,Part.Cylinder):continue
        if max(abs(a.Radius*2-d),abs(a.Center.x-x),abs(a.Center.y-y),abs(f.BoundBox.ZMin-z0),abs(f.BoundBox.ZMax-z1))<.001:return
    raise Exception(x,y,d,z0,z1)
# Otwór pod antenę, od strony wewnętrznej wolne pole Ø16 mm.
cyl(l,44,48,6.8,0,3)
assert l.common(Part.makeCylinder(3.399,5,V(44,48,-1))).Volume<1e-6
assert l.common(Part.makeCylinder(8,10,V(44,48,3))).Volume<1e-6
print('Antena Wi-Fi: przelot 6.8 mm, pole pod kolnierz 16 mm OK')
for x,y in H:
    cyl(b,x,150-y,7,3,11)
    cyl(b,x,150-y,2.5,2.5,11)
for x,y in L:
    cyl(b,x,150-y,2.5,13,23)
    cyl(l,x,y,3.6,0,23)
for x in (0,176):
    for y in (-25,183):cyl(b,x,y,5,0,5)
for part,delta in [('Podstawa',math.pi*(2.7**2-2.5**2)/4*(4*8.5+6*10)),('Pokrywa',math.pi*(3.8**2-3.6**2)/4*6*23)]:
    o,v=[json.load(open(part+'.'+a))['bodies'][0] for a in ('measure','variant')]
    assert v['closed'] and abs(o['volume_mm3']-v['volume_mm3']-delta)<.001
print('Osiowanie, uchwyty, tuleje i zmiana srednic OK')
def depth(s,p,q,d):
    line=Part.makeLine(V(*p),V(*q))
    t=s.common(line).Length
    assert abs(t-d)<.001,(p,t,d)
for z in [6,17]:
    depth(b,(-37,150,z),(-31,150,z),2.8)
    depth(l,(-37,0,z),(-31,0,z),2.8)
for s in (l,b):depth(s,(50,40,-1),(50,40,9),3)
for i,y in left+right:
    w=4 if i<12 else 5
    x=-37 if i<12 else 208
    # Cały przekrój przejścia przez bok podstawy ma być drożny.
    passage=Part.makeBox(5,2*w,2*w,V(x,150-y-w,23-2*w))
    assert b.common(passage).Volume<1e-6, i
    for dy,z,t in [(0,23-2*w+.01,0),(-w+.01,22,0),(w-.01,22,0),(0,23-2*w-.01,2.8),(w+.01,22,2.8),(-w-.01,22,2.8)]:
        depth(b,(x,150-y+dy,z),(x+5,150-y+dy,z),t)
    x=-25 if i<12 else 201
    depth(b,(x-5,150-y,7),(x+5,150-y,7),4.5)
for i,x,width in top:
    w=width/2
    passage=Part.makeBox(width,7,12,V(x-w,169,11))
    assert b.common(passage).Volume<1e-6, i
    for dx,z,t in [(0,11.01,0),(-w+.01,22,0),(w-.01,22,0),(0,10.99,2.8),(w+.01,22,2.8),(-w-.01,22,2.8)]:
        depth(b,(x+dx,170,z),(x+dx,175,z),t)
    depth(l,(x,-25,20),(x,-20,20),2.8)
assert abs(b.BoundBox.ZMax-25.6)<.001
for x,y in posts:cyl(b,x,150-y,7,3,11)
x,y,rw,rh=rail
for yy in (y+.01,y+rh/2,y+rh-.01):
    depth(b,(x-1,150-yy,10.99),(x+rw+1,150-yy,10.99),rw)
    depth(b,(x+rw/2,150-yy,2.9),(x+rw/2,150-yy,12),8.1)
for side,wall,k,ranges in lip:
    for a,c in ranges:
        def point(d,z):
            return ((a+c)/2,wall+k*d,z) if side in 'GD' else (wall+k*d,150-(a+c)/2,z)
        depth(b,point(-1,24),point(3,24),1.8)
        depth(b,point(-1,24),point(.4,24),0)
        depth(b,point(1.5,23),point(1.5,26),2.6)
        depth(b,point(-1,25.5),point(3,25.5),1.3)
print('Warga 2.6 mm, luz 0.4 mm, listwa i 5 podpór OK')
print('Scianki, 17 otwartych wyjsc i 14 mostkow OK')
l.rotate(V(),V(1,0,0),180)
l.translate(V(0,150,46))
def box(x,y,z,a,h,d):
    return Part.makeBox(a,h,d,V(x,150-y-h,z))
pcb=box(0,0,11,170,150,1.6)
for x,y in H:pcb=pcb.cut(Part.makeCylinder(1.6,3,V(x,150-y,10)))
env=[]
for i,y in left:env.append(box(-17.3,y-7.7,12.6,26.3,15.4,14))
for i,y in right:
    w=12.16 if i not in (14,15) else 17.24
    env.append(box(160,y-w/2,12.6,30.3,w,18))
for x,w in [(39.38,20.32),(69.38,20.32),(89.54,10.16)]:
    env.append(box(x-w/2,-12.4,12.6,w,24,18))
u=box(81.9,12.8,12.6,45.7,25.4,21.5)
env.extend([u,box(92,52,12.6,23,14,18)])
for y in (82,99,116,133):env.append(box(90,y-3,12.6,25,6,21))
for x,y in [(133,30),(123,91),(123,123)]:env.append(box(x,y-5,12.6,25,10,15))
vol=Part.makeCompound(env)
for s,t in [(b,l),(b,pcb),(l,pcb),(b,vol),(l,vol)]:
    v=s.common(t).Volume
    print('Kolizja mm3',v)
    assert abs(v)<1e-5
print('Luz IRM, obwiednie - pokrywa',u.distToShape(l)[0],vol.distToShape(l)[0])
assert abs(u.distToShape(l)[0]-8.9)<.001 and vol.distToShape(l)[0]>3
# Sprawdzenie pasowania wargi powyżej płaszczyzny styku.
guide=b.common(Part.makeBox(250,192,3,V(-37,-17,23.001)))
gap=guide.distToShape(l)[0]
print('Najmniejszy luz wargi do pokrywy',gap)
assert abs(gap-.4)<.001
# Przestrzeń śrub M3 oraz śrub uchwytów razem z łbami.
for x,y in L:
    shank=Part.makeCylinder(1.5,23,V(x,150-y,23))
    assert l.common(shank).Volume<1e-6
    assert b.common(shank).Volume<1e-6
    assert pcb.common(shank).Volume<1e-6 and vol.common(shank).Volume<1e-6
for x,y in H:
    head=Part.makeCylinder(3,3,V(x,150-y,12.6))
    assert vol.common(head).Volume<1e-6 and l.common(head).Volume<1e-6
for x in [0,176]:
    for y in [-25,183]:
        screw=Part.makeCylinder(2,5,V(x,y,0)).fuse(Part.makeCylinder(5,5,V(x,y,5)))
        assert b.common(screw).Volume<1e-6 and l.common(screw).Volume<1e-6
print('Przestrzeń śrub OK')
pcb.exportStep('PCB.step')
Part.makeCompound([b,l,pcb,*env]).exportStep("Przymiarka.step")
doc=A.openDocument('Obudowa.FCStd')
for o in doc.Objects: print(o.Name,o.Visibility,o.Shape.isValid(),o.Shape.BoundBox)

cover=doc.getObject('Pokrywa_z_opisami').Shape
assert cover.isValid() and len(cover.Solids)==1
cyl(cover,44,102,6.8,43,46)
assert cover.common(Part.makeCylinder(3.399,5,V(44,102,42))).Volume<1e-6
