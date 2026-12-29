import os,FreeCAD as App,Part
from build import leds
V=App.Vector
lid=Part.read('Pokrywa.step')
for i,x,y in leds:
 assert lid.common(Part.makeCylinder(3.1999,25,V(x,y,-1))).Volume<.000001
 c=Part.makeCylinder(4.7999,20,V(x,y,3)).cut(Part.makeCylinder(3.2001,20,V(x,y,3)))
 c=c.cut(Part.makeBox(11,2.2,10,V(x-5.5,y-6,14)))
 assert c.cut(lid).Volume<1e-5
 print('RPM',i,'bore + walls OK')
lid.rotate(V(),V(1,0,0),180)
lid.translate(V(0,150,46))
for d in ['Podstawa','Podstawa_bez_uszu']:
 b=Part.read(d+'.step')
 assert lid.common(b).Volume<1e-6
 print('Fit',d,'OK')
for x in (39.38,69.38):
 conn=Part.makeBox(20.32,24,18,V(x-10.16,150-11.6,12.6))
 print('FAN',x,'gap',lid.distToShape(conn)[0])
 assert lid.distToShape(conn)[0]>.5999
