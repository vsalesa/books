"""Paint two occlusion wedges on 832; reference only for diagnosis."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from estudio_aplicar_arcos_f1_f2 import load_helper,paint,O

# In registered drawing coordinates. First polygon: inter-toe wall;
# second: lower receiving surface falling away from the contact.
JOINTS = {
 'f1-f2': ([(1007,376),(1007,382),(1007,386),(1010,389),(1008,391),(1001,391),(996,389),(1002,386),(1004,382)],
           [(998,389),(1005,388),(1010,389),(1013,392),(1009,394),(1002,395),(996,393),(993,392)]),
 'f2-f3': ([(972,378),(972,382),(971,385),(970,387),(974,390),(973,392),(963,391),(958,389),(965,387),(968,384)],
           [(957,390),(965,389),(972,389),(977,391),(978,393),(973,396),(965,395),(958,393)])
}
RETURNS = [
 [(980,391),(988,392),(994,391),(998,389),(1000,390),(996,393),(988,395),(981,394)],
 [(1008,390),(1018,392),(1026,392),(1034,391),(1040,387),(1041,389),(1034,394),(1025,395),(1017,394),(1011,392)]
]
def field(size,pts,sigma):
    n=4
    m=Image.new('L',(size[0]*n,size[1]*n))
    ImageDraw.Draw(m).polygon([((x-O[0])*n,(y-O[1])*n) for x,y in pts],fill=255)
    w=gaussian_filter(np.asarray(m.resize(size,Image.Resampling.BOX),dtype=float)/255,sigma)
    return np.where(w>.009,w,0)
def apply(im, keys, strength=1., returns=False, floor_only=False):
    a=np.asarray(im,dtype=float); y,x=np.indices(a.shape[:2]); y+=O[1]
    wall=np.zeros(a.shape[:2]); floor=wall.copy()
    for key in keys:
        side,seat=JOINTS[key]
        ww=field(im.size,side,(.92,.76))
        ff=field(im.size,seat,(1.18,1.52))
        wall=np.maximum(wall,ww*(.40+.60*np.clip((y-379)/11,0,1)))
        floor=np.maximum(floor,ff*(.38+.62*np.clip((396-y)/7,0,1)))
    if returns:
        for p in RETURNS:floor=np.maximum(floor,.37*field(im.size,p,(.70,1.28)))
    q=np.maximum((0 if floor_only else 49)*wall,40*floor)*strength
    rng=np.random.default_rng(779)
    # Texture inside pigment, no positive halo or matching grid of dots.
    q*=np.clip(1+.12*gaussian_filter(rng.normal(size=q.shape),.42),.72,1.27)
    rgb=np.round(np.clip(a-q[...,None]*np.array([.97,1.,1.02]),0,255)).astype('uint8')
    lim=(x+O[0]>=948)&(x+O[0]<=1049)&(y>=372)&(y<=401)
    assert np.array_equal(rgb[~lim],a[~lim])
    assert np.array_equal(rgb[q==0],a[q==0])
    return Image.fromarray(rgb)
def build(base,ref):
    s=paint(base,True,['f1','f2'],.85); k=list(JOINTS)
    trials=[(834,apply(s,k[:1])),(835,apply(s,k[1:])),(836,apply(s,k)),
            (837,apply(s,k,1.,True)),(838,apply(s,k,1.,True,True))]
    return s,trials
def main():
    b,r=load_helper(*sys.argv[1:3])
    s,ts=build(b,r); picked=ts[3][1]
    box=(951-O[0],374-O[1],1049-O[0],403-O[1])
    crop=lambda im:im.crop(box)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    items=[('Original',r),('690',b),('832',s)]+[(str(n),im) for n,im in ts]+[('837 / Original · 50 %',Image.blend(picked,r,.5))]
    grid=Image.new('RGB',(960,1165),'#f4ede3')
    for j,(label,im) in enumerate(items):
        x,y=j%3*320,j//3*385
        d=ImageDraw.Draw(grid);d.text((x+4,y+6),label,fill='#38291f',font=font)
        grid.paste(im.resize((311,186),Image.Resampling.LANCZOS),(x+4,y+32))
        grid.paste(crop(im).resize((294,87),Image.Resampling.NEAREST),(x+4,y+229))
        grid.paste(crop(im),(x+4,y+327))
    grid.save('PIE_F1_F3_HUECOS_DE_APOYO_COTEJO.jpg',quality=90,optimize=True)
    red=np.asarray(s).copy(); red[np.any(red!=np.asarray(picked),axis=-1)]=[232,28,47]
    panel=Image.new('RGB',(1176,118),'#f4ede3')
    for j,(label,im) in enumerate([('Original',r),('832',s),('837',picked),('Rojo / Red vs 832',Image.fromarray(red))]):
        ImageDraw.Draw(panel).text((j*294+5,4),label,fill='#38291f',font=font)
        panel.paste(crop(im).resize((294,87),Image.Resampling.NEAREST),(j*294,26))
    panel.save('PIE_F1_F3_HUECOS_DE_APOYO_MICRORRECORTES.png',optimize=True)
    assert len({np.asarray(m).tobytes() for _,m in ts})==5
    for n,m in ts:
        diff=np.any(np.asarray(m)!=np.asarray(s),axis=-1)
        print(n,int(diff.sum()),int(diff[:,:985-O[0]].sum()),int(diff[:,985-O[0]:].sum()))

if __name__=='__main__':main()
