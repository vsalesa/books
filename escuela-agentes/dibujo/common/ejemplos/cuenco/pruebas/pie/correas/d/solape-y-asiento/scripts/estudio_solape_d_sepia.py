"""Repaint only the old heel trace with bounded sepia and split the new contact."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator
from estudio_reconstruccion_solape_d import source,field
W=np.array([.213,.715,.072])

def main():
 h=source(*sys.argv[1:4]);b,r=h['base'],h['ref']
 a=np.asarray(b,dtype=float); L=a@W
 y,x=np.indices(L.shape,dtype=float);x+=876;y+=175
 # Width of the existing dark trace in 690, not the full interior heel.
 points=[(290,1261,2.4),(296,1259,4.0),(303,1254,4.9),(309,1248,5.6),(315,1240,6.1),(319,1236,4.9),(322,1232,2.2)]
 Y,X,S=map(np.array,zip(*points)); yp=np.clip(y,Y[0],Y[-1])
 side=PchipInterpolator(Y,X)(yp); wide=PchipInterpolator(Y,S)(yp)
 def ramp(v,a,b):
    v=np.clip((v-a)/(b-a),0,1)
    return v*v*(3-2*v)
 gy=ramp(y,287,293)*ramp(-y,-325,-319)
 safe=((h['A']+h['B']+h['C'])==0)&(x<=1284)&(y<=338)
 mask=(1-ramp(np.abs(x-side),wide-2,wide+2))*gy*safe
 skin_t=(x>=1219)&(x<1241)&(y>=301)&(y<313)
 chrome=np.median(a[skin_t]-L[skin_t,None],axis=0)
 # Estimate luminance from two strips on the skin side; their nearest
 # measured difference is small, so cap the slope before extrapolating.
 s=gaussian_filter(L,1.3)
 v=lambda dx:map_coordinates(s,[yp-175,side+dx-876],order=1,mode='nearest')
 near,far=v(-10),v(-16)
 slope=np.clip((near-far)/6,-1.7,1.15)
 target=np.clip(near+slope*np.clip(x-(side-10),0,15),149,201)
 oldgrain=np.clip(L-gaussian_filter(L,1.15),-5,5)
 skin=target[...,None]+chrome+.40*oldgrain[...,None]
 # Two separate shapes, mostly under the existing region of D. The lower
 # receiving plane must not be another parallel stripe on the sidewall.
 lip=field(b.size,[(1253,326),(1260,321),(1268,313),(1274,305),(1277,296),(1280,290),
                   (1283,292),(1280,300),(1279,310),(1273,317),(1265,323),(1258,328)],.89)*safe
 recv=field(b.size,[(1238,332),(1250,328),(1260,324),(1269,320),(1273,316),
                    (1275,318),(1270,323),(1263,327),(1253,331),(1241,334)],1.35)*safe
 rgb=np.array([153.,148.,138.]); leath=(rgb+(.38*oldgrain-.32*(x-1271)+.27*(y-311))[...,None])
 projected=10+8*ramp(x,1239,1259)
 trials=[]
 for n,(s1,s2,s3) in {856:(1,0,0),857:(1,.82,0),858:(1,0,1),859:(1,.82,1),860:(.9,.70,.78)}.items():
    p=a+s1*mask[...,None]*(skin-a)
    p-=s3*(recv*projected)[...,None]
    p+=s2*lip[...,None]*(leath-p)
    q=np.uint8(np.rint(p.clip(0,255))); d=np.any(q!=a,axis=-1)
    assert not np.any(d&~safe)
    print(n,int(d.sum()),int((d&(h['D']>0)).sum()),int((d&(h['D']==0)).sum()))
    trials.append((str(n),Image.fromarray(q)))
 print('skin_chroma',list(np.round(chrome,2)))
 assert len({m.tobytes() for _,m in trials})==5
 chosen=trials[3][1]
 box=(1217,284,1290,345)
 crop=lambda im:im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(box)))
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
 grid=Image.new('RGB',(960,1020),'#f4ede3')
 for j,(label,im) in enumerate([('Original',r),('690',b)]+trials+[('859 / Original · 50 %',Image.blend(chosen,r,.5))]):
    xx,yy=j%3*320,j//3*340
    ImageDraw.Draw(grid).text((xx+4,yy+4),label,fill='#38291f',font=font)
    grid.paste(im.resize((311,186),Image.Resampling.LANCZOS),(xx+4,yy+24))
    grid.paste(crop(im).resize((146,122),Image.Resampling.NEAREST),(xx+4,yy+214))
    grid.paste(crop(im),(xx+156,yy+214))
 grid.save('PIE_TALON_D_SEPIA_COTEJO.jpg',quality=90,optimize=True)
 red=np.asarray(b).copy();red[np.any(red!=np.asarray(chosen),axis=-1)]=[232,28,47]
 panel=Image.new('RGB',(876,208),'#f4ede3')
 for j,(label,im) in enumerate([('Original',r),('690',b),('859',chosen),('Rojo / Red vs 690',Image.fromarray(red))]):
    ImageDraw.Draw(panel).text((j*219+5,4),label,fill='#38291f',font=font)
    panel.paste(crop(im).resize((219,183),Image.Resampling.NEAREST),(j*219,24))
 panel.save('PIE_TALON_D_SEPIA_MICRORRECORTES.png',optimize=True)

if __name__=='__main__':main()
