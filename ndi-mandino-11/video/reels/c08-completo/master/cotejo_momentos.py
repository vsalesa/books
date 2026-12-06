"""Generate a contact sheet of actual encoded frames in C08."""
from pathlib import Path
import subprocess
from io import BytesIO
from PIL import Image,ImageDraw
checks=[
('bloque2','sale-boca-abajo',(0.3,1.9,3.8)),
('bloque2','piedra-se-mueve-cuenco-no',(0.3,4.0,7.9)),
('bloque3','vuelve-a-bajar-el-cordel',(0.3,5.6,11.4)),
('bloque3','se-hace-a-un-lado',(0.3,4.4,8.1)),
]
im=Image.new('RGB',(800,530),'#ede1cb')
d=ImageDraw.Draw(im)
from PIL import ImageChops
for j,(folder,shot,ts) in enumerate(checks):
    clip=Path(folder)/(shot+'.mp4')
    assert clip.is_file(),clip
    stills=[]
    x=j*200+5
    for i, t in enumerate(ts):
        f=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(clip),'-frames:v','1','-vf','scale=90:160','-f','image2pipe','-c:v','png','-'])
        b=Image.open(BytesIO(f)).convert('RGB'); stills.append(b)
        row=22+i*166
        d.text((x+94,row+40),str(t)+' s',fill='#221a15')
        im.paste(b,(x,row))
    assert ImageChops.difference(stills[0],stills[-1]).getbbox()
    d.text((x,4),shot,fill='#221a15')
im.save('COTEJO_MOMENTOS.jpg',quality=91)
