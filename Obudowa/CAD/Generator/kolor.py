from finish import mesh,V,Part,App
lid=Part.read('Pokrywa.step').Solids[0]
tools=Part.Shape()
tools.read('Napisy.brp')
tools.translate(V(0,0,-.4))
body=lid.cut(tools)
ink=Part.makeCompound([f.extrude(V(0,0,-.2)) for f in tools.Faces if abs(f.BoundBox.ZMin-.2)<1e-6])
print(len(ink.Solids),len(body.Solids),lid.Volume,body.Volume,ink.Volume)
assert len(body.Solids)==1 and body.isValid() and ink.isValid() and len(ink.Solids)==len(tools.Solids)
assert abs(body.Volume+ink.Volume-lid.Volume)<.01
mesh(body,'Korpus')
mesh(ink,'Napisy')
doc=App.newDocument('OpenReku_Q2')
for name,shape in [('Korpus',body),('Napisy',ink)]:
 obj=doc.addObject('Part::Feature',name)
 obj.Shape=shape
doc.recompute()
doc.saveAs('Pokrywa_Q2.FCStd')
