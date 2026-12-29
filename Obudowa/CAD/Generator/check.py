import FreeCAD as A,Part,math,json
from build import H,L,left,right,posts,rail,lip,leds,supply,fans,tie_width
V=A.Vector
b=Part.read("Podstawa.step")
l=Part.read("Pokrywa.step")
assert all(o.isValid() and len(o.Solids)==1 for o in (b,l))
for model,dims in [(b,(248,260,42.2)),(l,(248,224,23))]:
    bb=model.BoundBox
    assert max(abs(p-q) for p,q in zip((bb.XLength,bb.YLength,bb.ZLength),dims))<.001
print('Gabaryty 248 x 260 mm, pokrywa 248 x 224 mm OK')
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
    for y in (-25,217):cyl(b,x,y,5,0,5)
for part,delta in [('Podstawa',math.pi*(2.7**2-2.5**2)/4*(4*8.5+6*10)),('Pokrywa',math.pi*(3.8**2-3.6**2)/4*6*23)]:
    o,v=[json.load(open(part+'.'+a))['bodies'][0] for a in ('measure','variant')]
    assert v['closed'] and abs(o['volume_mm3']-v['volume_mm3']-delta)<.001
print('Osiowanie, uchwyty, tuleje i zmiana srednic OK')
def depth(s,p,q,d):
    line=Part.makeLine(V(*p),V(*q))
    t=s.common(line).Length
    assert abs(t-d)<.001,(p,t,d)
for z in [6,17]:
    depth(b,(-34.5,144,z),(-29,144,z),2.8)
    depth(l,(-34.5,0,z),(-29,0,z),2.8)
for s in (l,b):depth(s,(50,40,-1),(50,40,9),3)
for i,x,y in leds:
    cyl(l,x,y,6.4,0,23)
    assert l.common(Part.makeCylinder(3.199,32,V(x,y,-1))).Volume<1e-6
print('D1 D2 przelot i linia widzenia OK')
for i,x,w in [(2,39.38,14),(3,69.38,14),(18,89.54,10)]:
    for dx in [-w/2+.1,0,w/2-.1]:
        depth(b,(x+dx,205.2,15),(x+dx,209,15),2.8)
        depth(l,(x+dx,-59,20),(x+dx,-55.2,20),2.8)
slots=[]
for side,group,width,height in [(-1,left,8,8),(-1,supply,10,12),(1,right,10,10),(1,fans,8,12)]:
    for i,y in group:
        w=width/2
        x=-34.5 if side==-1 else 210.5
        xc=(-23.5 if i==18 else -25) if side==-1 else (206 if i==12 else 203.5)
        pass_len=5
        passage=Part.makeBox(pass_len,width,height,V(x,150-y-w,23-height))
        assert b.common(passage).Volume<1e-6,i
        for dy,z,t in [(0,23-height+.01,0),(-w+.01,22,0),(w-.01,22,0),(0,23-height-.01,2.8),(w+.01,22,2.8),(-w-.01,22,2.8)]:
            depth(b,(x,150-y+dy,z),(x+pass_len,150-y+dy,z),t)
        depth(b,(xc-5.1,150-y,7),(xc+5.1,150-y,7),10-tie_width)
        tunnel=Part.makeBox(tie_width,8,3,V(xc-tie_width/2,150-y-4,6))
        assert b.common(tunnel).Volume<1e-6,i
        depth(b,(xc,150-y,3),(xc,150-y,12),6)
        slots.append(i)
assert sorted(slots)==list(range(2,19))
assert abs(b.BoundBox.ZMax-42.2)<.001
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
print('Scianki, 17 otwartych wyjsc i 17 mostkow OK')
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
# Kontrola obwiedni, jej pionowego wsuwania, wyjścia przewodów i mostków.
pm=box(121,-40,9,29,34,16)
assert b.common(box(120.41,-40.59,9.01,30.18,35.18,38)).Volume<1e-6
print("PM do pokrywy",pm.distToShape(l)[0])
assert pm.distToShape(l)[0]>15
assert l.common(box(121,-40,25,29,34,18)).Volume<1e-6
assert abs(pm.distToShape(pcb)[0]-6)<.001
for x in (128,137):
    assert b.common(box(x-2.75,-41.9,3.4,5.5,38.8,3)).Volume<1e-6
    depth(b,(x,173,3.41),(x,173,9.1),2.6)
    for y in (-41.9,-6):
        assert b.common(box(x-2.5,y,4,5,1.9,30)).Volume<1e-6
for v in [box(-33.5,-7,12.01,16.2,10,10.99),box(150,-40,11.01,24,34,22),box(176,-19,6,26,19,34),
          box(100,-52.9,10,87,8.9,21),box(114,-55,10,66,11,21),box(177,-44,10,21.49,20,21),box(177,-44,12.01,31,20,18),
          box(190.3,0,9,10.7,20,24),box(190.3,-18,9,10.7,38,24),
          box(190.3,10.46,13,21.4,10,10)]:
    for m in (b,l,pcb,*env):
        assert m.common(v).Volume<1e-6
assert b.common(box(118,-44,26,93.5,44,18)).distToShape(l)[0]>.59
print('Shelly 29 x 34 x 16, wsuwanie, 2 mostki, strefy przewodow i odstep od pokrywy OK')
env.append(pm)
vol=Part.makeCompound(env)
for s,t in [(b,l),(b,pcb),(l,pcb),(b,vol),(l,vol)]:
    v=s.common(t).Volume
    print('Kolizja mm3',v)
    assert abs(v)<1e-5
print('Luz IRM, obwiednie - pokrywa',u.distToShape(l)[0],vol.distToShape(l)[0])
assert abs(u.distToShape(l)[0]-8.9)<.001 and vol.distToShape(l)[0]>.599
# Sprawdzenie pasowania wargi powyżej płaszczyzny styku.
guide=b.common(Part.makeBox(250,226,3,V(-34.5,-17,23.001)))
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
    for y in [-25,217]:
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

for i,x,y in leds:
    cyl(cover,x,150-y,6.4,23,46)
    line=Part.makeCylinder(3.199,34,V(x,150-y,12.6))
    assert cover.common(line).Volume<1e-6
    assert vol.common(line).Volume<1e-6
    assert b.common(line).Volume<1e-6
print('Obie pokrywy, otwory RPM nad D1 i D2 OK')
