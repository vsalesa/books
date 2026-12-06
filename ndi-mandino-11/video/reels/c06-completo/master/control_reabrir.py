import os,bpy
s=bpy.context.scene
assert s.frame_end==24700 and s.render.fps==24
seq=list(s.sequence_editor.sequences)
vid=sorted((x for x in seq if x.type=='MOVIE'),key=lambda x:x.frame_final_start)
aud=[x for x in seq if x.type=='SOUND']
assert len(vid)==103 and len(aud)==1
assert all(x.filepath.startswith('//bloque') and os.path.isfile(bpy.path.abspath(x.filepath)) for x in vid)
assert aud[0].sound.filepath.startswith('//../../../../audiolibro/') and os.path.isfile(bpy.path.abspath(aud[0].sound.filepath))
assert vid[0].frame_final_start==1 and vid[-1].frame_final_end==24701
assert all(x.frame_final_end==y.frame_final_start for x,y in zip(vid,vid[1:]))
print('Proyecto reabierto: 103 cortes contiguos y Santa H; rutas relativas válidas.')
