import json,sys,subprocess,pathlib
from pathlib import Path
src=Path(__file__).parent
H=[(20,5),(144,5),(30,145),(140,145)]
L=[(x,y) for x in (-29,111,205) for y in (-17,159)]
left=[(i+4,15.25+i*17) for i in range(8)]
right=[(12,15.46),(13,41.46),(16,58.46),(17,75.46),(14,104.92),(15,133.92)]
top=[(2,39.38,14),(3,69.38,14),(18,89.54,10)]
posts=[(54.5,7),(103,5),(164,28.5),(164,88.5),(164,119.5)]
rail=(10.8,6,2.8,140)
# Położenie wewnętrznej powierzchni ściany, kierunek do wnętrza, zakresy odcinków.
# Dla ścian bocznych zakresy liczone od górnej krawędzi PCB, dla pozostałych od lewej.
lip=[
    ('G',171.2,-1,[(-21,30),(48,61),(97,104),(118,197)]),
    ('D',-13.2,1,[(-21,104),(118,197)]),
    ('L',-33.2,1,[(-9,9)]+[(21+17*j,26+17*j) for j in range(7)]+[(141,151)]),
    ('P',209.2,-1,[(-9,8),(23,34),(48.5,51.5),(65.5,68.5),(83,98),(112,127),(141,151)])]
def model(lid):
    part='Pokrywa' if lid else 'Podstawa'
    Y=lambda y:y if lid else 150-y
    cmd=[]
    def add(c,**p):cmd.append(dict(command=c,params=p))
    def box(name,op,x,y,z,a,b,h):
        add('solid.box',corner=[x,y,z],length=a,width=b,height=h,operation=op,name=name,**({'body_name':part} if op=='new' else {}))
    def cyl(name,op,x,y,z,d,h):
        add('solid.cylinder',base=[x,Y(y),z],diameter=d,height=h,operation=op,name=name)
    add('parameters.add',name='otwor',expression='3.6 mm' if lid else '2.5 mm')
    if lid: add('parameters.add',name='antena',expression='6.8 mm')
    low=-24 if lid else -16
    box(part,'new',-36,low,0,248,190,23)
    add('solid.fillet',name='Naroza R9',edges=[[x,y,10] for x in (-36,212) for y in (low,low+190)],radius=9)
    box('Wnetrze','cut',-33.2,low+2.8,3,242.4,184.4,22)
    add('solid.fillet',name='Promien wewnetrzny',edges=[[x,y,12] for x in (-33.2,209.2) for y in (low+2.8,low+187.2)],radius=6.2)
    if not lid:
        for i,(x,y) in enumerate(H,1):
            cyl(f'Dystans H{i}','join',x,y,3,7,8)
            cyl(f'Pilot H{i}','cut',x,y,2.5,'otwor',10)
        for i,(x,y) in enumerate([(x,y) for x in (0,176) for y in (-33,175)],1):
            box(f'Nasada {i}','join',x-9,min(Y(y),Y(y+(10 if y<0 else -10))),0,18,10,5)
            cyl(f'Ucho {i}','join',x,y,0,18,5)
            cyl(f'Montaz {i}','cut',x,y,-1,5,7)
    for i,(x,y) in enumerate(L,1):
        cyl(f'Tuleja {i}','join',x,y,3,10.6,20)
        cyl(f'Sruba {i}','cut',x,y,-1 if lid else 13,'otwor',25 if lid else 11)
    if lid:
        cyl('Antena Wi-Fi SMA RP-SMA','cut',44,48,-1,'antena',5)
        for i,x in enumerate((16,54.38,139)):
            box('Zebro '+str(i+1),'join',x-1.2,-22,3,2.4,186,4)
    else:
        for x,slots in [(-25,left),(201,right)]:
            for i,y in slots:
                box(f'Podpora J{i}','join',x-4.5,Y(y)-3,3,9,6,9)
                box(f'Opaska J{i}','cut',x-2.25,Y(y)-4,6,4.5,8,3)
        for i,y in left:box('J'+str(i),'cut',-37,Y(y)-4,15,5,8,10)
        for i,y in right:box('J'+str(i),'cut',208,Y(y)-5,13,5,10,12)
        for i,x,w in top:
            box('J'+str(i),'cut',x-w/2,170,11,w,5,14)
        x,y,w,h=rail
        box('Listwa pod J4-J11','join',x,Y(y+h),3,w,h,8)
        for i,(x,y) in enumerate(posts,1):
            cyl(f'Podparcie PCB {i}','join',x,y,3,7,8)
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
