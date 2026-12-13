"""Model the aged strap and its join independently, without repainting the outline."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
exec(src.read_text().split(chr(10)+'panel=')[0])
B=np.array(panels[3][1])
right=oldright+.88*add
u=(X-left)/np.maximum(1,right-left)
h=stitch-Y
zone=(Y>=340)&(Y<396)&(h>1.3)&(u>.04)&(u<.95)
mask=smooth((Y-340)/10)*smooth((h-1.3)/2.8)*smooth((u-.04)/.12)*smooth((.95-u)/.12)*zone
# Broad non-uniform reflection on the face; shade the turning plane independently.
broad=18*np.exp(-((u-.37-.10*np.sin((Y-340)/18))/.26)**2)
broad*=.48+.52*g(1081,361,22,18,-.2)
turn=-11*np.exp(-((u-.76)/.19)**2)*smooth((Y-350)/11)
# Light chipped segments have varying lengths and never join as a ruled edge.
breaks=np.zeros_like(Y,dtype=float)
for xc,yc,a,w,l,t in [(1065,353,13,1.3,4,.48),(1071,363,8,2.1,3,-.4),(1082,370,12,1,3,.32),
                      (1067,374,9,1.7,4,.8),(1074,382,14,.8,4,.48),(1061,386,10,1.1,2.3,.55)]:
    dx=X-xc;dy=Y-yc
    A0=np.exp(-.5*((dx-t*dy)/w)**2-.5*(dy/l)**2)
    A1=np.exp(-.5*((dx-.8-t*(dy-.51))/w)**2-.5*((dy-.51)/l)**2)
    breaks+=a*(A0-.55*A1)
contact=-12*np.exp(-((h-4.1)/2.45)**2)*g(1081,383,21,12,.09)
comp=[('Original anclado',near_ref),('452 · control',Image.fromarray(B))]
for n,lab,shift in [(466,'Claro que gira',broad+turn),
                    (467,'Acentos de desgaste',breaks),
                    (468,'Giro + desgaste + asiento',broad+turn+breaks+contact)]:
    F=np.uint8(np.clip(np.rint(B.astype(float)+(mask*shift)[...,None]),0,255))
    assert np.array_equal(F[~zone],B[~zone]) and np.array_equal(F[Y>=stitch],B[Y>=stitch])
    print(n,np.sum(np.any(F!=B,axis=-1)))
    comp.append((str(n)+' · '+lab,Image.fromarray(F)))
# Candidate 469: sparse anchored cords only; keep light model and leather fixed.
box=(1043,374,1101,410)
S=4
shapes=[
    (1054.5,396.6,[(0,0),(.72,.15),(2.08,1.51),(2.6,3.8),(2.15,5.2)]),
    (1065.2,393.6,[(0,0),(-1.3,1.5),(-1.12,3.15),(.39,4.2),(1.2,4.4)]),
    (1070.5,391.7,[(0,0),(.65,1.3),(.45,3.5),(-.86,5.2)]),
    (1084.8,387.1,[(0,0),(-.2,.89),(.23,2.1),(1.48,2.9),(2.36,3.15)]),
    (1090.9,387.4,[(0,0),(.51,1.5),(.34,2.75)]),
]
def cord_layer():
    cv=Image.new('RGBA',((box[2]-box[0])*S,(box[3]-box[1])*S))
    d=ImageDraw.Draw(cv)
    for num,(sx0,sy0,points) in enumerate(shapes):
        def project(dx,dy):
            return [(round((sx0-box[0]+x+dx)*S),round((sy0-box[1]+y+dy)*S)) for x,y in points]
        d.line(project(.48,.45), fill=(42,29,25,163), width=4+num%2,joint='curve')
        d.line(project(0,0), fill=(175,157,129,169+8*(num%3)),width=3+num%2,joint='curve')
        d.line(project(-.24,-.26)[1:-1],fill=(199,182,155,162),width=2,joint='curve')
    return cv.resize((box[2]-box[0],box[3]-box[1]),Image.Resampling.LANCZOS)
cord=cord_layer()
F=Image.fromarray(B)
F.paste(cord,box[:2],cord)
arr=np.array(F)
patch=np.zeros_like(Y,dtype=bool);patch[box[1]:box[3],box[0]:box[2]]=True
assert np.array_equal(arr[~patch],B[~patch]) and np.any(arr!=B)
print(469,np.sum(np.any(arr!=B,axis=-1)))
comp.append(('469 · Hilos con raíz propia',F))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(comp):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+85,y+22+j*132))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((210,125)),(x+13,y+291))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_LUZ_Y_UNION_COTEJO.jpg',quality=84,optimize=True)
