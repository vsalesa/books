"""Línea de tiempo editable de C01. Requiere regenerar previamente hd_shots/."""
from pathlib import Path
import bpy,json,os
root=Path(__file__).resolve().parent
s=bpy.context.scene
s.name='C01 · Cadencia A · sin ilustraciones reutilizadas'
s.render.fps=24;s.frame_start=1;s.frame_end=23095
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100;s.render.use_sequencer=True
s.view_settings.view_transform='Standard';s.view_settings.look='None'
e=s.sequence_editor_create()
rows=json.loads((root/'PLANOS_SIN_REPETIR.json').read_text())
assert len(rows)==len({r['sha256_imagen'] for r in rows})
for i,r in enumerate(rows):
 a,b,k=r['start'],r['end'],r['id'];n=b-a
 actual=root/'hd_shots'/f'{a:05}-{n:04}-{k}.mp4'
 assert actual.is_file(),actual
 x=e.sequences.new_movie(f"{i+1:02} · {r['nombre']}",str(actual),2,a+1)
 x.frame_final_end=b+1
 x.filepath='//'+actual.relative_to(root).as_posix()
 s.timeline_markers.new(r['nombre'],frame=a+1)
f=root/'audio/C01_SANTA_H.mp3'
sound=e.sequences.new_sound('Santa H · pista íntegra',str(f),1,1)
sound.sound.filepath='//audio/C01_SANTA_H.mp3'
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'C01_PROYECTO_BLENDER.blend'),relative_remap=False)
print('planos',len(rows),'strips',len(e.sequences),'audio',sound.sound.filepath,'fotogramas',s.frame_end)
