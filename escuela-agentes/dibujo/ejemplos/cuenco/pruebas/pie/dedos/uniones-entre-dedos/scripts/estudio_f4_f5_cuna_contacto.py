"""Study where the junction becomes a contact shadow instead of widening all shadows."""
from pathlib import Path
src=Path(__file__).with_name('estudio_f4_f5_apoyo_grafito.py')
exec(src.read_text().split('# Observe the junction')[0])

xs=[982,990,997,1004,1010,1017,1026,1035]
def edge(ys):
    return PchipInterpolator(xs,ys)(np.clip(X,xs[0],xs[-1]))
# Keep the hard narrow edge under the visible pads, opening only at the toe junction.
hi=edge([392,392,391,388.2,389.5,391,392,391])
low=edge([393,394,395,395,395.1,395,394,393])
from scipy.ndimage import map_coordinates
safe=(X>=982)&(X<=1035)&(Y>=387)&(Y<=399)
mask=smooth((Y-hi+.18)/1.07)*smooth((low-Y)/2.45)*smooth((X-982)/6)*smooth((1035-X)/7)
lift=g(990,395,9,1.9,-.08)+.67*g(1024,396,9,1.65,-.08)
deep=np.clip((low-Y)/np.maximum(.3,low-hi),0,1)
grain=np.random.default_rng(337).normal(0,1,A.shape[:2])
tests=[
 (337,'Cuña corta en el valle',-21*mask*(.72+.28*deep)),
 (338,'Descargar los flancos',9*lift),
 (339,'Cuña y flancos claros',-19*mask*(.55+.45*deep)+7*lift),
 (340,'Apoyo desigual sin línea',-17*mask*(.63+.37*deep)*(1+.12*grain)+10*lift),
]
out=[('Original: encaje local',r2),('Control: estudio 312',study)]
for n,label,v in tests:
    arr=np.uint8(np.clip(np.rint(A+(safe*v)[...,None]),0,255))
    y,x=np.nonzero(np.any(arr!=A,axis=-1));print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert np.array_equal(arr[~safe],A[~safe])
    out.append((f'{n} · {label}',Image.fromarray(arr)))
w=262;im=Image.new('RGB',(3*w,835),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*w+8,i//3*415+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate((m,Image.blend(r2,m,.5))):
        im.paste(q.crop((969,359,1058,405)).resize((244,102),Image.Resampling.LANCZOS),(x,y+20+j*103))
    im.paste(m.crop((873,275,1134,431)).resize((215,112),Image.Resampling.LANCZOS),(x+15,y+226))
    q=(r if i==0 else m).copy();q.thumbnail((150,72),Image.Resampling.LANCZOS);im.paste(q,(x+47,y+340))
im.save('PIE_F4_F5_CUNA_CONTACTO_COTEJO.jpg',quality=78,optimize=True)
