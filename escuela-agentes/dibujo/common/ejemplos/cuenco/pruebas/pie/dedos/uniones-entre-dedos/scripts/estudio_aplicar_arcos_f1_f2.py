"""Repaint lower toe arcs from hand-marked coordinates; reference only for the comparison."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter
from estudio_arcos_f1_f2 import load_helper, BASE, REF, O, BOX, PchipInterpolator

def paint(im, shape, ids, contact):
    old=np.asarray(im,dtype=float)
    y,x=np.indices(old.shape[:2],dtype=float); x+=O[0]; y+=O[1]
    out=old.copy(); mask=np.zeros(y.shape,dtype=bool)
    rng=np.random.default_rng(413)
    tooth=gaussian_filter(rng.normal(size=y.shape),.42)
    for k in ids:
        bp=BASE[k]; rp=(REF if shape else BASE)[k]
        xlo,xhi=rp[0][0],rp[-1][0]
        src=PchipInterpolator(*zip(*bp))(np.clip(x,bp[0][0],bp[-1][0]))
        dst=PchipInterpolator(*zip(*rp))(np.clip(x,xlo,xhi))
        # Sample non-edge colors separately, at fixed nearby interior depths.
        sm=gaussian_filter(old,(1.05,1.05,0))
        def sample(yy):
            return np.stack([map_coordinates(sm[:,:,i],[yy-O[1],x-O[0]],order=1,mode='nearest') for i in range(3)],axis=-1)
        skin=sample(src-7.5); floor=sample(np.minimum(src+9,400))
        t=np.clip((x-xlo)/(xhi-xlo),0,1)
        end=np.minimum(1,np.minimum((x-xlo+.55)/2.4,(xhi-x+.55)/2.4)).clip(0,1)
        dist=y-dst
        pigment=(3+(13+5*np.sin(t*np.pi*1.6))*contact)*np.exp(np.clip(dist,-30,0)/2.6)
        rebuilt_skin=skin-pigment[:,:,None]+(tooth*(1.9+3.1*contact)*np.exp(np.clip(dist,-25,0)/4))[:,:,None]
        seat=(3+22*contact)*np.exp(-np.maximum(dist-.4,0)/(1.65+.65*np.sin(t*np.pi)))
        rebuilt_floor=floor-seat[:,:,None]+(tooth*(1.5+3*contact)*np.exp(-np.maximum(dist,0)/5))[:,:,None]
        a=np.clip(.5-dist/1.35,0,1)[...,None]
        blend=a*rebuilt_skin+(1-a)*rebuilt_floor
        w=np.minimum(np.clip((y-np.minimum(src,dst)+5)/3,0,1),np.clip((np.maximum(src,dst)+6-y)/3,0,1))*end
        mask|=(w>0)
        out=out*(1-w[...,None])+blend*w[...,None]
    p=np.uint8(np.round(out.clip(0,255)))
    assert np.array_equal(p[~mask],np.asarray(im)[~mask])
    return Image.fromarray(p)

def main():
    base,ref=load_helper(*sys.argv[1:3])
    runs=[(829,paint(base,True,['f1'],.34)),(830,paint(base,True,['f2'],.34)),
          (831,paint(base,True,['f1','f2'],.34)),(832,paint(base,True,['f1','f2'],.85)),
          (833,paint(base,False,['f1','f2'],.85))]
    xx,yy=O
    crop=lambda im: im.crop((969-xx,366-yy,1053-xx,402-yy))
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    grid=Image.new('RGB',(960,860),'#f4ede3')
    items=[('Original',ref),('690',base)]+[(str(n),im) for n,im in runs]+[('832 / Original · 50 %',Image.blend(runs[3][1],ref,.5))]
    for j,(label,im) in enumerate(items):
        x,y=j%4*240,j//4*430
        d=ImageDraw.Draw(grid);d.text((x+4,y+6),label,fill='#38291f',font=font)
        grid.paste(im.resize((232,138),Image.Resampling.LANCZOS),(x+4,y+33))
        grid.paste(crop(im).resize((232,99),Image.Resampling.NEAREST),(x+4,y+191))
        grid.paste(crop(im),(x+4,y+314))
        d.text((x+4,y+369),'Pie / 2.76× / 1:1',fill='#38291f',font=font)
    grid.save('PIE_F1_F2_ARCOS_PINTADOS_COTEJO.jpg',quality=90,optimize=True)
    b=np.asarray(base)
    for n,im in runs:
        t=np.asarray(im); d=np.any(b!=t,axis=-1)
        print(n,int(d.sum()),int(d[:,1003-xx:].sum()),int(d[:,:1003-xx].sum()))
    assert len({np.asarray(i).tobytes() for _,i in runs})==len(runs)
    chosen=runs[3][1]
    red=np.asarray(base).copy()
    red[np.any(b!=np.asarray(chosen),axis=-1)]=[232,28,47]
    panel=Image.new('RGB',(1008,138),'#f4ede3')
    for j,(label,m) in enumerate([('Original',ref),('690',base),('832',chosen),('Rojo / Red vs 690',Image.fromarray(red))]):
        ImageDraw.Draw(panel).text((j*252+5,4),label,fill='#38291f',font=font)
        panel.paste(crop(m).resize((252,108),Image.Resampling.NEAREST),(j*252,26))
    panel.save('PIE_F1_F2_ARCOS_PINTADOS_MICRORRECORTES.png',optimize=True)

if __name__=='__main__':main()
