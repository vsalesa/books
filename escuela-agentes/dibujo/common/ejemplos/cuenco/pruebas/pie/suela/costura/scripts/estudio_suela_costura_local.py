"""Small-scale stitch and edge-wear trials; reference used only in the comparison."""
from pathlib import Path
src=Path(__file__).with_name('estudio_suela_canto_distal.py')
exec(src.read_text().split('measures=')[0])

# Correct the synthetic repeated highlight first, without changing the outer contour.
line=path([945,960,976,992,1009,1028,1042],[403,405,406,406,404.8,401,398])
floor_rgb=np.stack([gaussian_filter(B[...,ch].astype(float),(.65,3.8)) for ch in range(3)],axis=-1)
damp=np.exp(-.5*((Y-line+.4)/1.9)**2)*span(946,1037,11)
damp*= np.clip((B.mean(axis=-1)-floor_rgb.mean(axis=-1)-1)/17,0,1)
removed=B*.0+np.minimum(floor_rgb,B)
quiet=B*(1-.96*damp[...,None])+.96*damp[...,None]*removed
# Three observed kinds of interruption, manually spaced: short loss, fold of thread,
# nick on the turned edge; intentionally not a regular series.
gaps=-8*g(967,405,2.1,1.05,.10)-14*g(1003,405,1.9,.9,-.32)
nick=-12*g(1016,403.5,2.65,1.3,-.24)+12*g(1016,402.2,2.7,.6,-.24)
wrap= (26*g(984,405,1.0,2.9,-.05) + 10*g(985.6,405.6,.6,1.7,-.12)
       -15*g(982.7,405.5,.75,2.3,.10)-12*g(984.2,407.7,2.15,.85,.08))
safe=(X>=946)&(X<=1037)&(Y>=396)&(Y<=414)
# 329 removes both old stitch edges before rebuilding; previous variants only tamp down highlights.
top_y=np.broadcast_to(line-4.1,Y.shape)
bot_y=np.broadcast_to(line+4.0,Y.shape)
sample=lambda yy:np.stack([map_coordinates(B[...,ch].astype(float),[yy,X],order=1,mode='nearest') for ch in range(3)],axis=-1)
t=smooth((Y-(line-2.9))/5.7)[...,None]
rebuild=(1-t)*sample(top_y)+t*sample(bot_y)
blend=(np.exp(-.5*((Y-line+.4)/2.65)**2)*span(947,1037,15)*safe)[...,None]
few=(safe*(gaps+.9*nick+.75*wrap+8*g(981,403.3,4.2,.75,.03)))[...,None]
tests=[
 (325,'Atenuar el ribete',quiet),
 (326,'Dos mordidas',quiet+(safe*(gaps+nick))[...,None]),
 (327,'Puntada que gira',quiet+(safe*(gaps+nick+wrap))[...,None]),
 (328,'Giro con luz escasa',quiet+(safe*(gaps+.7*nick+.64*wrap))[...,None]),
 (329,'Reconstruir el borde',B*(1-blend)+rebuild*blend+few),
]
out=[('Original: encaje de la suela',r2),('Control: estudio 312',study)]; variants={}
for n,label,v in tests:
    arr=np.uint8(np.clip(np.rint(v),0,255))
    y,x=np.nonzero(np.any(arr!=B,axis=-1))
    print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert 946<=x.min()<=x.max()<=1037 and 391<=y.min()<=y.max()<=420
    out.append((f'{n} · {label}',Image.fromarray(arr)))
    variants[n]=arr
w=270; im=Image.new('RGB',(4*w,840),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%4*w+8,i//4*420+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate((m,Image.blend(r2,m,.5))):
        im.paste(q.crop((938,388,1045,424)).resize((253,85),Image.Resampling.LANCZOS),(x,y+20+j*86))
    im.paste(m.crop((873,275,1134,431)).resize((218,117),Image.Resampling.LANCZOS),(x+18,y+192))
    q=(r if i==0 else m).copy();q.thumbnail((208,101),Image.Resampling.LANCZOS);im.paste(q,(x+25,y+311))
im.save('PIE_SUELA_COSTURA_LOCAL_COTEJO.jpg',quality=78,optimize=True)
