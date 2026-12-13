"""Study a small contour change in F5 without adding pigment or copying the reference."""
from pathlib import Path
src=Path(__file__).with_name('estudio_f4_f5_apoyo_grafito.py')
exec(src.read_text().split('# Observe the junction')[0])
from scipy.ndimage import map_coordinates
safe=(X>=1005)&(X<=1053)&(Y>=383)&(Y<=399)
nail=((X-1019)/9.6)**2+((Y-379)/8.8)**2
flare=smooth((Y-383)/4.2)*smooth((399-Y)/4.0)*smooth((nail-1.11)/.56)
window=smooth((X-1005)/5)*smooth((1053-X)/5)
tests=[
 (341,'Base baja, sin más sombra',0*X,-2.0*g(1023,391,13,5,.02)),
 (342,'Punta vuelve hacia dentro',1.9*g(1033,389,13,6,-.22),-1.4*g(1025,391,12,4,.02)),
 (343,'Lateral con salida más larga',-1.55*g(1038,388,10,5,-.05),-2.8*g(1029,392,9,4,-.14)),
 (344,'Borde inferior asimétrico',1.3*g(1010,392,9,5,.07)-1.0*g(1040,389,8,4,-.13),-2.1*g(1027,392,10,4,-.17)),
]
out=[('Original: encaje de dedos',r2),('Control: estudio 312',study)]
for n,label,dx,dy in tests:
    xx=X+dx*flare*window; yy=Y+dy*flare*window
    arr=np.uint8(np.clip(np.rint(np.stack([map_coordinates(A[...,ch].astype(float),[yy,xx],order=1,mode='nearest') for ch in range(3)],axis=-1)),0,255))
    y,x=np.nonzero(np.any(arr!=A,axis=-1));print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert np.array_equal(arr[~safe],A[~safe])
    assert np.array_equal(arr[nail<=1.11],A[nail<=1.11])
    out.append((f'{n} · {label}',Image.fromarray(arr)))
w=262;im=Image.new('RGB',(3*w,835),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*w+8,i//3*415+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate((m,Image.blend(r2,m,.5))):
        im.paste(q.crop((989,362,1055,404)).resize((244,102),Image.Resampling.LANCZOS),(x,y+20+j*103))
    im.paste(m.crop((873,275,1134,431)).resize((215,112),Image.Resampling.LANCZOS),(x+15,y+226))
    q=(r if i==0 else m).copy();q.thumbnail((150,72),Image.Resampling.LANCZOS);im.paste(q,(x+47,y+340))
im.save('PIE_F5_PERFIL_APOYO_COTEJO.jpg',quality=78,optimize=True)
