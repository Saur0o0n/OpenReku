import json,sys,subprocess,pathlib
from pathlib import Path
src=Path(__file__).parent
H=[(20,5),(144,5),(30,145),(140,145)]
L=[(x,y) for x in (-26.5,94,207.5) for y in (-51,159)]
left=[(i+4,15.25+i*17) for i in range(8)]
right=[(12,15.46),(13,41.46),(16,58.46),(17,75.46),(14,104.92),(15,133.92)]
leds=[(1,31.27,16),(2,57.27,16)]
tie_width=5.5
supply=[(18,-2)]
fans=[(2,-40.5),(3,-30.5)]
posts=[(54.5,7),(103,5),(164,28.5),(164,88.5),(164,119.5)]
rail=(10.8,6,2.8,140)
# Położenie wewnętrznej powierzchni ściany, kierunek do wnętrza, zakresy odcinków.
# Dla ścian bocznych zakresy liczone od górnej krawędzi PCB, dla pozostałych od lewej.
lip=[
    ('G',205.2,-1,[(-18.5,87),(101,113),(181,199.5)]),
    ('D',-13.2,1,[(-18.5,87),(101,199.5)]),
    ('L',-30.7,1,[(-43,-9),(5,9)]+[(21+17*j,26+17*j) for j in range(7)]+[(141,151)]),
    ('P',211.7,-1,[(-18,-6),(1,7),(23,34),(48.5,51.5),(65.5,68.5),(83,98),(112,127),(141,151)])]
def model(lid, ears=True):
    part='Pokrywa' if lid else 'Podstawa'
    if not ears: part='Podstawa_bez_uszu'
    Y=lambda y:y if lid else 150-y
    cmd=[]
    def add(c,**p):cmd.append(dict(command=c,params=p))
    def box(name,op,x,y,z,a,b,h):
        add('solid.box',corner=[x,y,z],length=a,width=b,height=h,operation=op,name=name,**({'body_name':part} if op=='new' else {}))
    def cyl(name,op,x,y,z,d,h):
        add('solid.cylinder',base=[x,Y(y),z],diameter=d,height=h,operation=op,name=name)
    add('parameters.add',name='otwor',expression='3.6 mm' if lid else '2.5 mm')
    if lid:
        add('parameters.add',name='antena',expression='6.8 mm')
        add('parameters.add',name='rpm',expression='6.4 mm')
    else:
        add('parameters.add',name='opaska',expression=f'{tie_width} mm')
    low=-58 if lid else -16
    box(part,'new',-33.5,low,0,248,224,23)
    add('solid.fillet',name='Naroza R9',edges=[[x,y,10] for x in (-33.5,214.5) for y in (low,low+224)],radius=9)
    box('Wnetrze','cut',-30.7,low+2.8,3,242.4,218.4,22)
    add('solid.fillet',name='Promien wewnetrzny',edges=[[x,y,12] for x in (-30.7,211.7) for y in (low+2.8,low+221.2)],radius=6.2)
    if not lid:
        for i,(x,y) in enumerate(H,1):
            cyl(f'Dystans H{i}','join',x,y,3,7,8)
            cyl(f'Pilot H{i}','cut',x,y,2.5,'otwor',10)
        if ears:
            for i,(x,y) in enumerate([(x,y) for x in (0,176) for y in (-67,175)],1):
                box(f'Nasada {i}','join',x-9,min(Y(y),Y(y+(10 if y<0 else -10))),0,18,10,5)
                cyl(f'Ucho {i}','join',x,y,0,18,5)
                cyl(f'Montaz {i}','cut',x,y,-1,5,7)
    for i,(x,y) in enumerate(L,1):
        cyl(f'Tuleja {i}','join',x,y,3,10.6,20)
        cyl(f'Sruba {i}','cut',x,y,-1 if lid else 13,'otwor',25 if lid else 11)
    if lid:
        cyl('Antena Wi-Fi SMA RP-SMA','cut',44,48,-1,'antena',5)
        for i,x in enumerate((16,54.38,139)):
            box('Zebro '+str(i+1),'join',x-1.2,1 if x==139 else -56,3,2.4,163 if x==139 else 220,4)
        box('Przerwa nad D2','cut',52,9,3,5,14,5)
        for i,x,y in leds:
            cyl(f'Tunel RPM {i}','join',x,y,3,'rpm + 3.2 mm',20)
            # Spłaszczenie tylko przy wtyku, od wysokości druku 14 mm.
            box(f'Luz FAN{i}', 'cut', x-6,y-6,14,12,2.2,10)
            cyl(f'RPM FAN{i} D{i}','cut',x,y,-1,'rpm',25)
    else:
        for x,slots in [(-25,left),(-23.5,supply),(203.5,fans+right[1:]),(206,right[:1])]:
            for i,y in slots:
                box(f'Podpora J{i}','join',x-5,Y(y)-3,3,10,6,9)
                box(f'Opaska J{i}','cut',f'{x} mm - opaska/2',Y(y)-4,6,'opaska',8,3)
        for i,y in left:box('J'+str(i),'cut',-34.5,Y(y)-4,15,5,8,10)
        for i,y in right:box('J'+str(i),'cut',210.5,Y(y)-5,13,5,10,12)
        for i,y in supply:box('J18 5V','cut',-34.5,Y(y)-5,11,5,10,14)
        for i,y in fans:box(f'J{i} sterowanie','cut',210.5,Y(y)-4,11,5,8,14)
        x,y,w,h=rail
        box('Listwa pod J4-J11','join',x,Y(y+h),3,w,h,8)
        for i,(x,y) in enumerate(posts,1):
            cyl(f'Podparcie PCB {i}','join',x,y,3,7,8)
        # Komora licznika. Współrzędne w rzucie od górnej lewej krawędzi PCB.
        def wall(name,x,y,w,d,h=39.2):
            box('PM '+name,'join',x,Y(y+d),3,w,d,h)
        wall('tyl',118.4,-44,2,43)
        wall('przegroda FAN',120.4,-44,55.6,2)
        wall('uskok',174,-42,2,21)
        wall('kanal FAN',176,-23,35.1,2)
        wall('przegroda PCB',120.4,-3,90.7,2)
        wall('zebro przy J12',206.8,-8,2,5)
        box('PM przejscie do J12','cut',176,Y(0),6,26,4,38)
        # 29 x 34 x 16 mm, po 0.6 mm luzu przy ogranicznikach.
        wall('szyna tylna',120.4,-40.6,4.1,35.2,6)
        wall('szyna przednia',144,-40.6,6.6,35.2,6)
        wall('prog pod zaciskami',150.6,-40.6,2,35.2,8)
        for k,y in enumerate((-42,-5.4)):
            wall('ustalanie tyl '+str(k),120.4,y,4.1,1.4,10)
            wall('ustalanie przod '+str(k),144,y,8.6,1.4,10)
        wall('mostek',124.5,-26,19.5,6,6)
        for xc in (128,137):
            box('PM opaska '+str(xc),'cut',f'{xc} mm - opaska/2',Y(-19),3.4,'opaska',8,3)
        lower,upper=[],[]
        for side,wall,k,ranges in lip:
            for j,(a,b) in enumerate(ranges,1):
                along=side in 'GD'
                mid=(a+b)/2 if along else Y((a+b)/2)
                def point(dist,z):
                    t=round(wall+dist*k,3)
                    return [mid,t,z] if along else [t,mid,z]
                def strip(start,end,z,h,title):
                    at=round(min(wall+k*start,wall+k*end),3)
                    w=round(end-start,3)
                    dims=(a,at,z,b-a,w,h) if along else (at,Y(b),z,w,b-a,h)
                    box(f'{title} {side}{j}','join',*dims)
                strip(-.5,2.2,18.6,4.4,'Nasada wargi')
                strip(.4,2.2,23,2.6,'Warga')
                lower.append(point(2.2,18.6))
                upper.append(point(.4,25.6))
        add('solid.chamfer',name='Skos od spodu',edges=lower,distance=2)
        add('solid.chamfer',name='Naprowadzenie pokrywy',edges=upper,distance=.6)
    Path(part+'.json').write_text(json.dumps(dict(commands=cmd),indent=2))
if __name__=='__main__':
    for lid in (False,True):model(lid)
    model(False, ears=False)
