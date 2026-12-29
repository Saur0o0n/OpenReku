from pathlib import Path
import json
root=Path('/usr/share/OrcaSlicer/profiles/Qidi')
def profile(kind,name):
 a=json.loads((root/kind/(name+'.json')).read_text())
 if 'inherits' in a:a={**profile(kind,a.pop('inherits')),**a}
 return a
for kind,name in [('machine','Qidi Q2 0.4 nozzle'),('process','0.20mm Standard @Qidi Q2'),('filament','Generic PETG @Qidi')]:
 a=profile(kind,name)
 if kind=='process':a.update(initial_layer_print_height='0.2',wall_loops='4',elefant_foot_compensation='0',initial_layer_line_width='0.42',brim_type='no_brim',wall_generator='arachne',enable_prime_tower='1',bottom_shell_layers='5')
 if kind=='machine':a.update(printer_settings_id=name)
 if kind=='filament':
  for n,c in [(1,'#F1F1F1'),(2,'#192C3C')]:
   a.update(filament_colour=[c])
   Path(f'f{n}.json').write_text(json.dumps(a))
 else:Path(kind+'.json').write_text(json.dumps(a))
