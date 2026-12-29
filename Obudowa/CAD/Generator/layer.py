import re,math
from pathlib import Path
lines=Path('out/plate_1.gcode').read_text().split('SET_PRINT_STATS_INFO CURRENT_LAYER=115\n')[1].splitlines()
x=y=0
for cx in [75.77,101.77]:
 angles=[];rs=[]
 for l in lines:
  if not l.startswith(('G1 ','G0 ')):continue
  v={p:float(n) for p,n in re.findall(r'([XYE])(-?[0-9.]+)',l)}
  a,b=v.get('X',x),v.get('Y',y)
  if v.get('E',0)>0 and (a,b)!=(x,y) and math.hypot(a-cx,b-81)<5.2:
   for j in range(10):
    dx=x+(a-x)*j/10-cx
    dy=y+(b-y)*j/10-81
    angles.append(math.degrees(math.atan2(dy,dx)))
    rs.append(math.hypot(dx,dy))
  x,y=a,b
 angles.sort()
 gap=max(b-a for a,b in zip(angles,angles[1:]+[angles[0]+360]))
 print(cx,len(angles),min(rs),max(rs),gap)
 assert gap<5 and min(rs)>3.1
