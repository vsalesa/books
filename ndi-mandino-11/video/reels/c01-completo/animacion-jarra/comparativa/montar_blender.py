"""Monta dos exposiciones sobre el mismo dibujo. Blender 4.3.2, VSE."""
from pathlib import Path
import bpy
root=Path(__file__).resolve().parent
for label,fps in (('A',8),('B',12)):
    s=bpy.data.scenes.new(label+' · '+str(fps)+' dibujos/s')
    s.render.resolution_x=540
    s.render.resolution_y=960
    s.render.resolution_percentage=100
    s.render.fps=24
    s.frame_start=1
    s.frame_end=132
    s.render.use_sequencer=True
    s.view_settings.view_transform='Standard'
    s.view_settings.look='None'
    s.render.image_settings.file_format='FFMPEG'
    s.render.ffmpeg.format='MPEG4'
    s.render.ffmpeg.codec='H264'
    s.render.ffmpeg.constant_rate_factor='HIGH'
    edit=s.sequence_editor_create()
    step=24//fps
    files=sorted((root/label).glob('*.png'))
    assert len(files)*step==132
    for i,p in enumerate(files):
        strip=edit.sequences.new_image(p.stem,str(p),1,1+i*step)
        strip.frame_final_duration=step
        strip.transform.scale_x=540/467
        strip.transform.scale_y=960/832
    assert len(edit.sequences)==len(files)
    s.render.filepath=str(root/(label+'_JARRA.mp4'))
    bpy.context.window.scene=s
    bpy.ops.render.render(animation=True,scene=s.name)
bpy.context.window.scene=bpy.data.scenes.get('A · 8 dibujos/s')
for scene in bpy.data.scenes:
    if scene.sequence_editor:
        for strip in scene.sequence_editor.sequences:strip.directory='//'+scene.name[0]+'/'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'CADENCIA_JARRA.blend'),relative_remap=False)
