"""Wycięcie kołyski z gotowego STEP w celu szybkiej przymiarki."""
from finish import Part,V,mesh
b=Part.read('Podstawa.step')
sample=b.common(Part.makeBox(40,43,16,V(116,151,0)))
assert sample.isValid() and len(sample.Solids)==1
mesh(sample,'Proba_Shelly')

# Prawy górny narożnik z H2 i P3. Dwa mostki FAN można przymierzyć przy okazji.
corner=b.common(Part.makeBox(99,78,43,V(116,117,0)))
assert corner.isValid() and len(corner.Solids)==1
mesh(corner,'Proba_J12')
