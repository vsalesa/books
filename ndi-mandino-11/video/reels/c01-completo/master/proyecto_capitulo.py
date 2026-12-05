"""Proyecto editable en Blender 4.3.2, sin dependencias de una ruta privada.
Usa los recursos relativos junto al archivo .blend. El render final verificado
está hecho con montar_master.py para reproducir sin cambios todos los estilos ASS.
"""
from pathlib import Path
import math,json,bpy
root=Path(__file__).resolve().parent
s=bpy.context.scene
s.name='C01 · Santa H · Cadencia A'
s.render.fps=24
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100
s.render.use_sequencer=True
s.view_settings.view_transform='Standard';s.view_settings.look='None'
s.frame_start=1;s.frame_end=23095
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.audio_codec='AAC'
e=s.sequence_editor_create()
rows=json.loads((root/'PLANOS_MASTER.json').read_text())
relative_images=[]; relative_videos=[]
def fill(s,w,h,detail):
 factor=max(1080/w,1920/h)*(1.149 if detail else 1)
 s.transform.scale_x=factor;s.transform.scale_y=factor
for i,r in enumerate(rows):
 a=round(r['desde']*24)+1
 b=round(rows[i+1]['desde']*24)+1 if i+1<len(rows) else 23096
 p=root/r['recurso'];name=f"{i+1:02} · {r['nombre']}"
 if p.suffix.lower()=='.mp4':
    start=a
    j=1
    while start<b:
      v=e.sequences.new_movie(f'{name} [{j}]',str(p),2,start)
      end=min(b,start+max(1,v.frame_duration))
      v.frame_final_end=end;relative_videos.append((v,r['recurso']))
      if r['nombre']=='llegada_A_HD' and end<b:
         hold=e.sequences.new_image(name+' · pausa',str(root/'frames/llegada-sosten.jpg'),2,end)
         hold.frame_final_duration=b-end
         relative_images.append((hold,'frames'))
         end=b
      start=end;j+=1
 else:
    x=e.sequences.new_image(name,str(p),2,a)
    x.frame_final_duration=b-a
    fill(x,x.elements[0].orig_width,x.elements[0].orig_height,r['detalle'])
    relative_images.append((x,p.parent.relative_to(root).as_posix()))
    if r['nombre'] in {'redes','daro','carbon','marcas','salma-condicion','mapa-final'}:
       s.timeline_markers.new(r['nombre'],frame=a)
audio=root/'audio/C01_SANTA_H.mp3'
sound=e.sequences.new_sound('Santa H · pista íntegra',str(audio),1,1)
if sound is None:raise RuntimeError('No se pudo importar audio')
s.timeline_markers.new('Jarra · cadencia A',frame=8033)
s.timeline_markers.new('Carbón · 57 exposiciones',frame=1775)
# Editable cue strips from locution. Final export uses preserved original ASS.
tim=json.loads((root/'timing.json').read_text())
for a,b,sub in tim['spans'][3:]:
 st=max(1,round(a*24)+1);en=max(st+1,math.floor(b*24)+1)
 x=e.sequences.new_effect(sub[:40],type='TEXT',channel=3,frame_start=st,frame_end=en)
 x.text=sub.lstrip('—');x.font_size=51;x.location=(.50,.19);x.wrap_width=.80
 x.use_shadow=True;x.use_box=True
for x,d in relative_images:x.directory='//'+d+'/'
for x,f in relative_videos:x.filepath='//'+f
sound.sound.filepath='//audio/C01_SANTA_H.mp3'
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'C01_PROYECTO_BLENDER.blend'),relative_remap=False)
print('planos',len(rows),'strips',len(e.sequences),'audio',sound.sound.filepath,'fotogramas',s.frame_end)
