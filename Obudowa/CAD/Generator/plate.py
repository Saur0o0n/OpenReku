from zipfile import ZipFile,ZIP_DEFLATED
import json,re
with ZipFile('out/OpenReku.3mf') as src, ZipFile('Pokrywa_OpenReku_QIDI_Q2.3mf','w',compression=ZIP_DEFLATED) as dst:
 for path in src.namelist():
  f=src.read(path)
  if path=='Metadata/project_settings.config':
   s=json.loads(f)
   s.update(first_layer_print_sequence=['2','1'],wipe_tower_x=['80'],wipe_tower_y=['240'],prime_tower_width='110',filament_colour=['#F1F1F1','#192C3C'])
   f=json.dumps(s,indent=2).encode()
  elif path=='3D/3dmodel.model':
   f,n=re.subn(rb'(<item objectid="3" [^>]*?transform=")[^"]+',rb'\g<1>1 0 0 0 1 0 0 0 1 44.5 65 0',f)
   assert n==1
  elif path=='Metadata/model_settings.config':
   f=f.replace(b'value="Assembly"',b'value="OpenReku_13_RPM_248"')
  dst.writestr(path,f)
