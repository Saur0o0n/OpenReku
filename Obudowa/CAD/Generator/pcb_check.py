"""Mechaniczne odstępy podpór i śrub w rzucie na PCB. Uruchom z plikiem KiCad v1.3."""
from build import rail,posts,H,L
import math,sys,pcbnew as k
b=k.LoadBoard(sys.argv[1])
# Opis (xmin, ymin, xmax, ymax, promień zaokrąglenia dodany do obrysu).
def rect(x,y,w,h):return (x,y,x+w,y+h,0)
def circle(x,y,r):return (x,y,x,y,r)
def gap(a,b):
    return math.hypot(max(0,a[0]-b[2],b[0]-a[2]),max(0,a[1]-b[3],b[1]-a[3]))-a[4]-b[4]
def closest(a,items):
    return min((gap(a,p),name) for name,p in items)
screws=[('H'+str(i),circle(x,y,3.5)) for i,(x,y) in enumerate(H,1)]
screws += [('M3 pokrywa',circle(x,y,5.3)) for x,y in L]
screws += [('M4 mocowanie',circle(x,y,5)) for x in (0,176) for y in (-67,175)]
supports=[('Listwa',rect(*rail))]+[(f'P{i}',circle(x,y,3.5)) for i,(x,y) in enumerate(posts,1)]
pads=[];holes=[];vias=[]
for f in b.GetFootprints():
    ref=f.GetReference()
    for pad in f.Pads():
        if not pad.GetDrillSize().x:continue
        r=pad.GetBoundingBox()
        x,y=k.ToMM(r.GetPosition())
        w,h=k.ToMM(r.GetSize())
        if ref.startswith('H'):
            assert k.ToMM(pad.GetPosition())==H[int(ref[1:])-1]
        (pads if pad.GetAttribute()==k.PAD_ATTRIB_PTH else holes).append((ref+'.'+pad.GetNumber(),rect(x,y,w,h)))
for v in b.GetTracks():
    if isinstance(v,k.PCB_VIA):
        x,y=k.ToMM(v.GetPosition())
        vias.append((f'{x},{y}',circle(x,y,k.ToMM(v.GetWidth(k.B_Cu))/2)))
print('Kontrola obrysów pól i otworów, mm')
for cat in [pads,holes,vias,screws]: print(len(cat),end=' ')
print()
for name,a in supports:
    info=[closest(a,cat) for cat in (pads,holes,vias,screws)]
    print(name, [(round(d,3),n) for d,n in info])
    assert min(d for d,n in info)>.5
    assert min(a[0],a[1],170-a[2],150-a[3])>=a[4]
for name,a in screws[:4]:
    print(name,'do THT',closest(a,pads))
    assert closest(a,pads)[0]>0
if len(sys.argv)>2:
    from pathlib import Path
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="206mm" height="203mm" viewBox="0 0 206 203"><rect width="206" height="203" fill="#f3f6f7"/><g font-family="DejaVu Sans,sans-serif" fill="#182f40">']
    def text(x,y,t,size=3,color="#182f40",anchor='start'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{t}</text>')
    def dot(x,y,r,col):
        svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
    text(18,10,'OpenReku  v1.3    /    Podparcie płytki',5)
    text(18,17,'Widok od strony elementów   •   Góry rysunku i płytki są zgodne',3.3)
    svg.append('<g transform="translate(18 24)"><rect width="170" height="150" fill="#ffffff" stroke="#26475d" stroke-width=".45"/>')
    colors=['#dd4121','#366489','#00967d','#b0bfd1']
    for group,col in [(pads,colors[1]),(holes,colors[3]),(vias,colors[2]),(screws[:4],'#293a51'),(supports,colors[0])]:
        for n,(x,y,x2,y2,r) in group:
            if r:dot(x,y,r,col)
            else:svg.append(f'<rect x="{x}" y="{y}" width="{x2-x}" height="{y2-y}" fill="{col}"/>')
            if col=='#293a51' or (col==colors[0] and r):
                text(x,y+.9,n,2.4,'#fff','middle')
    svg.append('</g>')
    for x,col,label in zip([20,62,112,151],colors,['Podpory','Pola THT','Przelotki','Pozostałe otwory']):
        dot(x,182,1.7,col)
        text(x+4,183,label)
    text(18,191,'H1–H4    Dystanse M3     /     P1–P5    Podpory Ø7 mm     /     Listwa    2,8 × 140 mm')
    text(18,197,'Pola THT pokazano jako prostokąty obejmujące całą powierzchnię pola.',2.7)
    svg.append('</g></svg>')
    Path(sys.argv[2]).write_text(''.join(svg))

# Położenie otworów celowniczych i przypisanie kanałów RPM.
from build import leds
refs={f.GetReference():f for f in b.GetFootprints()}
for i,x,y in leds:
    f=refs[f'D{i}']
    pins=[k.ToMM(p.GetPosition()) for p in f.Pads()]
    c=tuple(sum(v)/len(v) for v in zip(*pins))
    assert math.dist((x,y),c)<.001
    assert f.GetFPID().GetLibItemName()=='LED_D3.0mm'
    net=f'/FAN{i}_TACH_RAW'
    for ref in (f,refs[f'J{i+1}']):
        assert net in [p.GetNetname() for p in ref.Pads()]
    print(f'D{i}, J{i+1}, {net}, oś LED {c} mm')
