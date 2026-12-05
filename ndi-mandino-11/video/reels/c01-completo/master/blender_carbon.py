from pathlib import Path
import bpy,json
p=Path(__file__).resolve().parent
s=bpy.context.scene
s.name='C01 · carbón por poses'
s.frame_start=1
s.frame_end=132
s.render.fps=24
s.render.resolution_x=1080
s.render.resolution_y=1920
s.render.resolution_percentage=100
s.render.use_sequencer=True
s.view_settings.view_transform='Standard'
s.view_settings.look='None'
e=s.sequence_editor_create()
rows=json.loads((p/'poses_carbon.json').read_text())['exposiciones']
for row in rows:
 f=p/'poses_carbon_refinadas'/row['archivo']
 x=e.sequences.new_image(f.stem,str(f),1,row['fotograma'])
 x.frame_final_duration=row['exposicion']
 x.transform.scale_x=1080/941
 x.transform.scale_y=1920/1672
s.render.image_settings.file_format='FFMPEG'
s.render.ffmpeg.format='MPEG4'
s.render.ffmpeg.codec='H264'
s.render.ffmpeg.constant_rate_factor='PERC_LOSSLESS'
s.render.filepath=str(p/'carbon_A_HD_v2.mp4')
bpy.ops.render.render(animation=True)
for strip in e.sequences:strip.directory='//poses_carbon_refinadas/'
bpy.ops.wm.save_as_mainfile(filepath=str(p/'CARBON_C01_A.blend'),relative_remap=False)
print('exposiciones',len(rows),'fotogramas',sum(x['exposicion'] for x in rows))
