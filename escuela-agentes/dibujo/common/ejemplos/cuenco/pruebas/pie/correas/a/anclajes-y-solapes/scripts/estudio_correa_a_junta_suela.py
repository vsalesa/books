"""Reconstruct where the two edges of strap A meet the upper sole."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_a_asiento_cercano.py')
exec(src.read_text().split('results=')[0])
# Hand-read landmarks from the locally aligned crops. Coordinates are
# approximate observations, not a tracing or source of reference pixels.
ref_marks=[(1059,390),(1098,377)]
control_marks=[(1046,392),(1077,382)]
result=[('Referencia anclada',near),('392 · control',origin)]
def edge(x):
    return c([1026,1044,1064,1085,1105,1126,1144],
             [398,393.6,387.8,381.4,375.4,369.4,364.0],x)
line=edge(X); d0=line-Y
bounds=(X>=1026)&(X<=1128)&(Y>=331)&(d0>0)
reach=smooth((43-d0)/41)
for n,label,dl,dr,sag in [
    (400,'Ambos extremos se trasladan',11,17,0),
    (401,'Mayor ancho hasta la junta',11,21,0),
    (402,'Cara baja con remate oblicuo',13,21,1.35)]:
    shift=c([1026,1046,1077,1128],[0,dl,dr,0],X)
    sx=X-shift*reach
    # Carry the position along the slope of the sole, not into the stitches.
    sy=edge(sx)-d0+sag*g(1093,378,8,2.4,-.3)
    sy=np.minimum(sy,edge(sx)-.16)
    face=np.stack([map_coordinates(Q[...,j].astype(float),[sy,sx],order=1,mode='nearest') for j in range(3)],axis=-1)
    gate=smooth(d0/.85)*smooth((Y-331)/3)*bounds
    F=np.uint8(np.clip(np.rint(Q*(1-gate[...,None])+face*gate[...,None]),0,255))
    assert np.array_equal(Q[~bounds],F[~bounds])
    yy,xx=np.where(np.any(F!=Q,axis=-1));print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])))
    result.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,760),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(result):
    x,y=i%3*320+6,i//3*380+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near,m,.5)]):
        panel.paste(q.crop((1024,322,1129,411)).resize((153,126)),(x+75,y+20+j*126))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((137,82)),(x+55,y+280))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+206,y+309))
    if i<2:
        for xx,yy in (ref_marks if i==0 else control_marks):
            a=x+75+(xx-1024)*153/105;b=y+20+(yy-322)*126/89
            d.line((a,b+5,a,b+12),fill='#e8a34b',width=2)
panel.save('PIE_CORREA_A_JUNTA_SUELA_COTEJO.jpg',quality=82,optimize=True)
