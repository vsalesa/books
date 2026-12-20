"""Existing study crops only. Never composes or saves a new study."""
import csv
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import binary_dilation
from lote_planos_1015 import registered,asim

DONORS=[
 ('A2','ANCLAS_1035',176,(1099,302,1115,322)),
 ('A3','VOLUMEN_1036',277,(1067,332,1077,359)),
 ('A4','UNIONES_1031',331,(1107,334,1125,351)),
 ('A5','UNIONES_1031',278,(1124,362,1148,377)),
 ('B2','VOLUMEN_1036',235,(1176,299,1205,314)),
 ('B4','UNIONES_1031',108,(1209,344,1217,358)),
 ('C1','TRAMOS_1032',167,(1171,215,1189,229)),
 ('C2','VOLUMEN_1036',90,(1221,230,1229,241)),
 ('C3','VOLUMEN_1036',92,(1241,206,1251,217)),
 ('D3','TRAMOS_1032',77,(1270,281,1277,291)),
 ('D4','ANCLAS_1035',57,(1236,343,1248,348)),
]
def run(original, retained, out):
    ref=registered(original)
    keep=np.asarray(Image.open(retained).convert("RGB"))
    sheet=Image.new("RGB",(1110,4*191),"#efe7dc");d=ImageDraw.Draw(sheet)
    selected=[]
    with open(out+'.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','donor','bounding_box_inclusive','pixels','adjacent_from_other_edit','overlaps'])
        for i,(tag,donor,count,(l,t,r,b)) in enumerate(DONORS):
            img=np.asarray(Image.open(f'{donor}_ESTUDIO.png').convert("RGB")); changed=(img!=keep).any(2)
            inside=np.zeros(changed.shape,bool);inside[t-175:b-174,l-876:r-875]=True
            m=changed&inside
            assert np.count_nonzero(m)==count,(tag,int(m.sum()))
            adjacent=int(np.count_nonzero(binary_dilation(m,iterations=2)&changed&~m))
            overlap=';'.join(k for k,a in selected if np.any(a&m))
            w.writerow([tag,donor,f'{l}:{t}:{r}:{b}',count,adjacent,overlap])
            selected.append((tag,m))
            cols=i%3*370; row=i//3*191
            d.text((cols+8,row+5),f'{tag}  {donor}  {count}px',fill='#221c17')
            l,t,r,b=l-882,t-181,r-869,b-168
            marked=img.copy(); marked[m]=[230,42,42]
            for j,(im,title) in enumerate(zip((ref,keep,img,marked),('REF','992','STUDY','DIFF'))):
                x=cols+j*91
                d.text((x+4,row+29),title,fill='#221c17')
                crop=asim(im[t:b,l:r]); crop.thumbnail((87,141))
                z=min(87/crop.width,141/crop.height)
                crop=crop.resize((max(1,int(crop.width*z)),max(1,int(crop.height*z))),Image.Resampling.NEAREST)
                sheet.paste(crop,(x+4,row+45))
    sheet.save(out+'.jpg',quality=90,optimize=True)
if __name__=='__main__': run(*sys.argv[1:])
