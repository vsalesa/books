"""Editar C08 en Blender. Tras montar_bloque.py para los tres bloques."""
import bpy,json,os,sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from fuente import pista
s=bpy.context.scene
s.name='C08 · La demostración del siglo · A Marcada'
s.render.fps=24;s.frame_start=1
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100;s.render.use_sequencer=True
s.view_settings.view_transform='Standard';s.view_settings.look='None'
e=s.sequence_editor_create()
rows=[]
for i in range(1,4):
 path=root/f'bloque{i}'/'planos.json'
 rows.extend((i,row) for row in json.loads(path.read_text()))
assert len({r['sha256'] for _,r in rows})==len(rows)
assert all(a['start_frame']+a['frames']==b['start_frame'] for (_,a),(_,b) in zip(rows,rows[1:]))
s.frame_end=rows[-1][1]['start_frame']+rows[-1][1]['frames']
for i,(bloque,r) in enumerate(rows):
 a=r['start_frame'];k=r['key'];n=r['frames']
 actual=root/f'bloque{bloque}'/(k+'.mp4')
 assert actual.is_file(),actual
 x=e.sequences.new_movie(f'{i+1:03} · {k}',str(actual),2,a+1)
 x.frame_final_end=a+n+1
 x.filepath='//'+actual.relative_to(root).as_posix()
 s.timeline_markers.new(k,frame=a+1)
p=pista(root)
sound=e.sequences.new_sound('Santa H · pista íntegra',str(p),1,1)
sound.sound.filepath='//'+os.path.relpath(p,root)
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'C08_PROYECTO_BLENDER.blend'),relative_remap=False)
print('planos',len(rows),'strips',len(e.sequences),'audio',sound.sound.filepath,'fotogramas',s.frame_end)
