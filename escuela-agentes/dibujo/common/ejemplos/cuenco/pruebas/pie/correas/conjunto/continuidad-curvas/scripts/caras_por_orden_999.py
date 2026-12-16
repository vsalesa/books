"""Diagnostic role ordering for the visible A5 and C3 faces. No repaint.
python caras_por_orden_999.py ORIGINAL.png SELECCION_999_ESTUDIO.png PERFILES_1001_ESTUDIO.png OUTPUT
"""
from pathlib import Path
import csv,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from lote_perfiles_1001 import read_ref

# Inclusive start / exclusive end rectangles in registered study coordinates.
# Roles are checked geometric hypotheses; sampling boxes are not masks.
Z={
 'A5':{
    'toe_control':(1047,375,1055,381),
    'leather_donor':(1059,382,1065,387),
    'wall_left':(1061,391,1065,395),
    'wall_center':(1065,391,1070,395),
    'wall_right':(1070,391,1074,395),
    'bed_control':(1061,398,1074,401),
 },
 'C3':{
    'front_upper':(1234,227,1238,231),
    'front_middle':(1231,231,1235,235),
    'front_lower_donor':(1230,238,1234,242),
    'gap_control':(1225,231,1229,235),
    'return_upper':(1244,225,1248,229),
    'return_lower':(1238,239,1242,243),
 }
}
REL={
 'A5':[('bed_control','wall_left'),('bed_control','wall_center'),('bed_control','wall_right'),('leather_donor','wall_center')],
 'C3':[('front_upper','return_upper'),('front_middle','gap_control'),('front_lower_donor','return_lower')]
}
COL={
 'A5':['#73d3ea','#a5dea8','#fbd770','#f5a651','#f4be78','#dd9be6'],
 'C3':['#fbdd75','#f5a650','#a5dea8','#73d3ea','#dd9be6','#b0aafa']
}
def values(m,q):
    l,t,r,u=q
    a=m[t-175:u-175,l-876:r-876]
    return np.percentile(a,[25,50,75])
def run(ref,base,candidate,dest):
    d=Path(dest);d.mkdir(exist_ok=True,parents=True)
    ims=[read_ref(ref),Image.open(base).convert('RGB'),Image.open(candidate).convert('RGB')]
    assert all(im.size==(434,259) for im in ims)
    planes=[np.asarray(z.convert('L'),dtype=float) for z in ims]
    with (d/'caras_por_orden_999.csv').open('w',newline='') as f, (d/'relaciones_caras_999.csv').open('w',newline='') as ff:
        w=csv.writer(f);w.writerow(['id','image','role','x0','y0','x1','y1','p25','median','p75'])
        ww=csv.writer(ff);ww.writerow(['id','image','positive_role','negative_role','median_difference','inner_quartiles_separated'])
        for k,zone in Z.items():
            for n,p in enumerate(planes):
                keys=['original','999','1001']; z={role: values(p,box) for role,box in zone.items()}
                for role,box in zone.items():w.writerow([k,keys[n],role,*box,*[round(x,2) for x in z[role]]])
                for a,b in REL[k]:
                    diff=float(z[a][1]-z[b][1])
                    stable=z[a][0]>z[b][2] if diff>0 else z[b][0]>z[a][2] if diff<0 else False
                    ww.writerow([k,keys[n],a,b,diff,int(stable)])
    out=Image.new('RGB',(912,580),'#f4f0e9')
    g=ImageDraw.Draw(out); ft=ImageFont.truetype('DejaVuSans.ttf',14);sm=ImageFont.truetype('DejaVuSans.ttf',12)
    g.text((8,5),'Sampling boxes on existing artwork only. Boxes test role ordering; they are not paintable masks.',font=ft,fill='#232323')
    for row,(k,(l,t,r,u)) in enumerate({'A5':(1040,372,1080,406),'C3':(1223,220,1254,248)}.items()):
        top=32+row*271
        for i,z in enumerate((*ims,Image.blend(ims[0],ims[2],.5))):
            X=8+i*226
            g.text((X,top),k+' '+('Original','999','1001','50% overlay')[i],font=ft,fill='#232323')
            crop=z.crop((l-876,t-175,r-876,u-175)).resize(((r-l)*5,(u-t)*5),Image.Resampling.NEAREST)
            q=ImageDraw.Draw(crop)
            for color,(_,box) in zip(COL[k],Z[k].items()):
                a,b,c,e=box;q.rectangle(((a-l)*5,(b-t)*5,(c-l)*5-1,(e-t)*5-1),outline=color,width=2)
            out.paste(crop,(X,top+22))
        for i,(color,role) in enumerate(zip(COL[k],Z[k])):
            x=8+(i%3)*221;y=top+202+(i//3)*21
            g.rectangle((x,y,x+12,y+11),fill=color);g.text((x+17,y),role.replace('_',' '),font=sm,fill='#232323')
    out.save(d/'CARAS_POR_ORDEN_999.jpg',quality=78,optimize=True)
if __name__=='__main__':run(*sys.argv[1:])
