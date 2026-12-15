"""Reconstruct the visible heel overlap on study 690, without warping."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter

def source(script,mat,original):
 old=sys.argv
 try:
    sys.argv=list(map(str,[script,mat,original]));s=Path(script).read_text();g={}
    exec(compile(s[:s.index('\nbest=int')],str(script),'exec'),g)
    return g
 finally:sys.argv=old

# The old painted shadow left a tail pointing up into the skin. Reclaim it
# with the tonality of neighbouring study skin, not pixels of the reference.
SKIN=[(1220,319),(1231,314),(1241,306),(1252,294),(1262,284),(1272,284),
      (1274,295),(1269,307),(1262,319),(1254,328),(1238,332),(1224,329)]
EDGE=[(1222,331),(1237,330),(1252,326),(1261,320),(1269,312),(1275,303),
      (1277,292),(1279,286),(1283,288),(1283,301),(1279,313),(1272,323),
      (1262,327),(1240,335),(1226,337)]
# A separate low receiving surface and broken transfer of contact shadow.
SEAT=[(1224,334),(1240,332),(1253,328),(1262,324),(1271,319),(1281,309),
      (1285,310),(1281,319),(1273,326),(1260,333),(1243,338),(1227,340)]
TURN=[(1264,318),(1273,309),(1278,301),(1282,292),(1284,297),(1281,309),
      (1277,318),(1269,325),(1262,327)]

def field(size,poly,sigma):
    n=4
    m=Image.new('L',(size[0]*n,size[1]*n))
    ImageDraw.Draw(m).polygon([((x-876)*n,(y-175)*n) for x,y in poly],fill=255)
    w=gaussian_filter(np.asarray(m.resize(size,Image.Resampling.BOX),float)/255,sigma)
    return np.where(w>.015,w,0)

def main():
 h=source(*sys.argv[1:4]);base,ref=h['base'],h['ref']
 a=np.asarray(base,dtype=float); y,x=np.indices(a.shape[:2],dtype=float);x+=876;y+=175
 # Avoid outer silhouette, stitching at lower edge, knot and other straps.
 guard=(x>=1218)&(x<=1285)&(y>=282)&((h['A']+h['B']+h['C'])==0)
 guard&=(y<np.interp(x,[1218,1230,1240,1255,1270,1285],[341,341,338,333,325,318])+1)
 m=field(base.size,SKIN,1.8)*guard
 edge=field(base.size,EDGE,1.05)*guard
 support=field(base.size,SEAT,1.40)*guard
 turn=field(base.size,TURN,1.30)*guard
 def fit(box):
    l,t,r,b=box; sub=(x>=l)&(x<r)&(y>=t)&(y<b)
    z=np.stack([np.ones(x.shape), (x-1248)/20, (y-308)/20],axis=-1)
    f=np.linalg.lstsq(z[sub], a[sub],rcond=None)[0]
    return z@f
 healed=fit((1219,301,1241,313))
 L=a@np.array([.213,.715,.072])
 detail=np.clip(L-gaussian_filter(L,1.18),-6,6)
 # Render local skin variation within the new mask; the sidewall remains
 # the same data. The reference serves only for the outlines and montage.
 healed=np.clip(healed-6*np.maximum((y-310)/21,0)[...,None],151,202)+.38*detail[...,None]
 leather=np.array([151,146,137],float)+((x-1262)*-.23+(y-314)*.29+.46*detail)[...,None]
 deck=np.array([188,182,171],float)+((x-1255)*-.1+.5*detail)[...,None]
 opts={851:(1,0,0,0),852:(1,1,0,0),853:(1,0,1,0),854:(1,1,1,.65),855:(.82,.74,.90,.70)}
 out=[]
 for n,(w1,w2,w3,w4) in opts.items():
    # Order matters: upper receiving plane, skin crossing old path, leather
    # edge in front and return stroke contained within the heel.
    q=a+(w3*support)[...,None]*(deck-a)
    q=q+(w1*m)[...,None]*(healed-q)
    q=q+(w2*edge)[...,None]*(leather-q)
    q=q+(w4*turn)[...,None]*((leather+16)-q)
    z=np.uint8(np.rint(q.clip(0,255))); d=np.any(z!=a,axis=-1)
    assert not np.any(d&~guard)
    print(n,int(d.sum()),int((d&(h['D']>0)).sum()),int((d&(h['D']==0)).sum()))
    out.append((str(n),Image.fromarray(z)))
 assert len({i.tobytes() for _,i in out})==5
 best=out[3][1]
 box=(1217,284,1290,345)
 crop=lambda im:im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(box)))
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
 grid=Image.new('RGB',(960,1020),'#f4ede3')
 for j,(label,im) in enumerate([('Original',ref),('690',base)]+out+[('854 / Original · 50 %',Image.blend(best,ref,.5))]):
    xx,yy=j%3*320,j//3*340
    ImageDraw.Draw(grid).text((xx+4,yy+4),label,fill='#38291f',font=font)
    grid.paste(im.resize((311,186),Image.Resampling.LANCZOS),(xx+4,yy+24))
    grid.paste(crop(im).resize((146,122),Image.Resampling.NEAREST),(xx+4,yy+214))
    grid.paste(crop(im),(xx+156,yy+214))
 grid.save('PIE_TALON_RECONSTRUCCION_D_COTEJO.jpg',quality=90,optimize=True)
 red=np.asarray(base).copy();red[np.any(red!=np.asarray(best),axis=-1)]=[232,28,47]
 panel=Image.new('RGB',(876,208),'#f4ede3')
 for j,(label,im) in enumerate([('Original',ref),('690',base),('854',best),('Rojo / Red vs 690',Image.fromarray(red))]):
    ImageDraw.Draw(panel).text((j*219+5,4),label,fill='#38291f',font=font)
    panel.paste(crop(im).resize((219,183),Image.Resampling.NEAREST),(j*219,24))
 panel.save('PIE_TALON_RECONSTRUCCION_D_MICRORRECORTES.png',optimize=True)

if __name__=='__main__':main()
