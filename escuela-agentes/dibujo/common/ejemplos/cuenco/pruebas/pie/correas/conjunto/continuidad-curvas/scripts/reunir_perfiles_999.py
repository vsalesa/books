"""One study assembled from verified, disjoint pixel supports; no repaint.
Usage: python reunir_perfiles_999.py ORIGINAL.png 992.png 994.png 995.png 996.png 998.png OUT
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates

def run(ref,base,s994,s995,s996,s998,dest):
    dest=Path(dest);dest.mkdir(exist_ok=True,parents=True)
    bimg=Image.open(base).convert('RGB');b=np.asarray(bimg);assert b.shape==(259,434,3)
    y,x=np.indices((259,434),dtype=float);X=x+876;Y=y+175
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    sources={id:np.asarray(Image.open(name).convert('RGB')) for id,name in [(994,s994),(995,s995),(996,s996),(998,s998)]}
    assert all(im.shape==b.shape for im in sources.values())
    diff={id:np.any(im!=b,axis=-1) for id,im in sources.items()}
    blocks=[
        ('A4+B1',998,X<1200,2494),
        ('D5',998,X>1220,60),
        ('A1',994,X<1000,314),
        ('B2',994,(X>1125)&(X<1160)&(Y<298),132),
        ('C4',995,(X>1258)&(Y<225),298),
        ('C1',996,(X>1138)&(Y<200),152),
        ('C2',996,(X>1138)&(Y>=200)&(Y<250),559),
    ]
    n=b.copy();painted=np.zeros(b.shape[:2],bool)
    plan=[]
    for ids,id,region,num in blocks:
        area=diff[id]&region
        assert np.count_nonzero(area)==num, (ids,int(area.sum()))
        assert not np.any(painted&area), ids
        n[area]=sources[id][area];painted|=area
        plan.append([ids,id,'selected',num,0])
    # Never paste a broken fragment of B3 or the discarded A4 or C4.
    for ids,id,area in [
        ('B3',994,diff[994]&(X>1100)&(Y>299)),
        ('A4',996,diff[996]&(X<1134)),
        ('C4',994,diff[994]&(X>1258)&(Y<225))]:
        plan.append([ids,id,'excluded',int(area.sum()),int((area&painted).sum())])
    assert np.array_equal(n[~painted],b[~painted])
    assert np.array_equal(n[diff[998]],sources[998][diff[998]])
    with (dest/'seleccion_999.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['id','source','status','pixels','overlap_with_selection']);wr.writerows(plan)
    after=Image.fromarray(n)
    after.save(dest/'SELECCION_999_ESTUDIO.png')
    p998=Image.fromarray(sources[998])
    d998=np.any(n!=sources[998],axis=-1)
    red=np.asarray(after.convert('L').convert('RGB')).copy();red[painted]=(233,33,45)
    new=np.asarray(after.convert('L').convert('RGB')).copy();new[d998]=(233,33,45)
    ims=(o,p998,after,Image.fromarray(red),Image.fromarray(new),Image.blend(o,after,.5))
    for k,box in {'PIE':(876,175,1310,434),'AB':(927,265,1170,375),'C':(1129,175,1288,241),'D5':(1248,251,1290,289)}.items():
        l,t,r,bot=box;z=1 if k=='PIE' else (3 if k=='D5' else 2);w=max((r-l)*z,156);h=(bot-t)*z
        panel=Image.new('RGB',(3*w+32,2*(h+25)+8),'#f4f0e9')
        f=ImageFont.truetype('DejaVuSans.ttf',14);dr=ImageDraw.Draw(panel)
        for i,(im,lab) in enumerate(zip(ims,('Original','998','999','Red vs 992','Red vs 998','Original / 999 50%'))):
           xx=8+i%3*(w+8); yy=4+i//3*(h+25)
           dr.text((xx,yy),k+' '+lab,fill='#232323',font=f)
           pic=im.crop((l-876,t-175,r-876,bot-175));panel.paste(pic.resize((pic.width*z,pic.height*z),Image.Resampling.NEAREST),(xx,yy+22))
        panel.save(dest/f'SELECCION_999_{k}.jpg',quality=84)
    print('Changed vs 992',painted.sum(),'vs 998',d998.sum())
if __name__=='__main__':run(*sys.argv[1:])
