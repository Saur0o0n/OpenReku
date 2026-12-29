"""Wykończenie pokrywy OpenReku v1.3 w FreeCAD. Uruchom w katalogu zawierającym STEP w orientacji druku."""
import FreeCAD as App,Part,MeshPart,sys
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
import xml.etree.ElementTree as ET
import re
from build import left,right,leds,supply,fans
V=App.Vector
tools=[]
font=TTFont('/usr/share/fonts/truetype/lato/Lato-Black.ttf')
glyphs=font.getGlyphSet()
class Pen(BasePen):
    def __init__(self,x,y,k,ky):
        super().__init__(glyphs)
        self.vec=lambda p:V(x+k*p[0],y+ky*p[1],-0.2)
        self.w=[]
    def _moveTo(self,p):
        self.p=self.first=self.vec(p)
        self.es=[]
    def line(self,q):
        if (q-self.p).Length>1e-6:self.es.append(Part.makeLine(self.p,q))
        self.p=q
    def _lineTo(self,p):self.line(self.vec(p))
    def curve(self,ps):
        b=Part.BezierCurve()
        b.setPoles([self.p]+list(map(self.vec,ps)))
        self.es.append(b.toShape())
        self.p=self.vec(ps[-1])
    def _curveToOne(self,*ps):self.curve(ps)
    def _qCurveToOne(self,*ps):self.curve(ps)
    def _closePath(self):
        self.line(self.first)
        self.w.append(Part.Wire(self.es))
    def done(self):
        if self.w:
            f=Part.makeFace(self.w,'Part::FaceMakerBullseye')
            o=f.extrude(V(0,0,0.8))
            assert o.isValid() and o.Volume>0
            tools.extend(o.Solids)
def label(text,x,y,h,align=0):
    scale=h/font['OS/2'].sCapHeight
    gs=[glyphs[font.getBestCmap()[ord(a)]] for a in text]
    step=lambda g:g.width*scale+0.32
    w=sum(map(step,gs))-0.32
    x-=w*align
    print(text,round(x,2),round(x+w,2))
    for g in gs:
        pen=Pen(x,y+h/2,scale,-scale)
        g.draw(pen)
        pen.done()
        x+=step(g)
def bar(x,y,w,h):tools.append(Part.makeBox(w,h,.8,V(x,y-h/2,-.2)))
def logo():
    k=82/1558.6
    for a in ET.parse('OpenReku-logo-white.svg').iter():
        if not a.tag.endswith('path'):continue
        x,y=47,56
        if 'transform' in a.attrib:
            dx=float(re.search(r'translate\((\d+)',a.attrib['transform'])[1])
            pen=Pen(x+k*(478+.09*dx),y+k*222,.09*k,-.09*k)
        else:pen=Pen(x,y,k,k)
        parse_path(a.attrib['d'],pen)
        pen.done()
def mesh(shape,path):
    m=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.022,AngularDeflection=.14,Relative=False)
    print(path,m.CountFacets,m.isSolid(),m.Volume)
    m.write(path+'.stl')
if __name__=='__main__':
    base=Part.read('Podstawa.step').Solids[0]
    lid=Part.read('Pokrywa.step').Solids[0]
    mesh(base,'Podstawa')
    mesh(lid,'Pokrywa_gladka')
    logo()
    label("PM MINI GEN3",135.5,-23,3.5,.5)
    label('PCB   V1.3',88,87,3.8,.5)
    bar(42,87,24,1.1)
    bar(110,87,24,1.1)
    for (i,y),t in zip(left,['NAWIEW','WYWIEW','CZERPNIA','WYRZUTNIA','V. WLOT','V. WYLOT','REZ. 1','REZ. 2']):
        bar(-28.5,y,4,1.6)
        label(str(i-4),-21.5,y,4)
        label(t,-14.5,y,3.2)
    for (i,y),t in zip(right,['230 V IN','FAN 1','FAN 2','REZERWA','BELIMO','MIX']):
        bar(205.5,y,4,1.6)
        label('J'+str(i),202.5,y,3.4,1)
        label(t,188.5,y,3.4,1)
    # D1 i D2 mają te same oznaczenia co złącza sterowania J2 i J3.
    fan_labels={1:'FAN1 WYLOT',2:'FAN2 WLOT'}
    for i,x,y in leds:
        fan,direction=fan_labels[i].split()
        label(fan,x,y-13,3.2,.5)
        label(direction,x,y-8,3.2,.5)
    for i,y in fans:
        t=fan_labels[i-1]
        bar(205.5,y,4,1.6)
        label(f'J{i}',202.5,y,3.1,1)
        label(t,192.5,y,3.1,1)
    for i,y in supply:
        bar(-28.5,y,4,1.6)
        label('5 V   J18',-21.5,y,3.4)
    label('230 V',180,28.5,4.6,.5)
    for pts in [[(155,-15),(162,-3),(148,-3)],[(156,-13),(153,-8.4),(155,-8.4),(154,-5),(157,-9.6),(155,-9.6)]]:
        wire=Part.makePolygon([V(x+5,y+37.5,-.2) for x,y in pts+[pts[0]]])
        o=Part.Face(wire).extrude(V(0,0,.8))
        if len(pts)==3:tri=o
        else:tools.append(tri.cut(o))
    print('Grawer',len(tools))
    cutters=Part.makeCompound(tools)
    cutters.exportBrep('Napisy.brp')
    out=lid.cut(cutters)
    print('Pokrywa',out.isValid(),len(out.Solids),out.Volume, lid.Volume-cutters.Volume*.75)
    assert out.isValid() and len(out.Solids)==1 and abs(out.Volume-lid.Volume+cutters.Volume*.75)<.02
    mesh(out,'Pokrywa')
    out.exportStep('Pokrywa_opisy.step')
    doc=App.newDocument('OpenReku')
    def item(name,shape):
        obj=doc.addObject('Part::Feature',name)
        obj.Shape=shape
        return obj
    a=item('Podstawa',base)
    item('Shelly_PM_Mini_Gen3_obrys',Part.makeBox(29,34,16,V(121,156,9))).Visibility=False
    b=item('Pokrywa',lid)
    c=item('Grawer',cutters)
    d=doc.addObject('Part::Cut','Pokrywa_z_opisami')
    d.Base=b
    d.Tool=c
    b.Visibility=c.Visibility=False
    doc.recompute()
    d.Placement=App.Placement(V(0,150,46),App.Rotation(V(1,0,0),180))
    doc.recompute()
    print(d.Shape.BoundBox)
    doc.saveAs('Obudowa.FCStd')
