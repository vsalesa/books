"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base = np.asarray(panels[3][1])
Y,X=np.indices(base.shape[:2])
ys=[285,300,318,337,352,365,376,388]
le=np.interp(Y,ys,[1046,1050,1055,1061,1062,1061,1058,1048])
ri=np.interp(Y,ys,[1065,1079,1093,1101,1108,1110,1108,1097])
seam=403.7-.259*(X-1047)
zone=(Y>=305)&(Y<=382)&(X>le+9)&(X<ri-8)&(Y<seam-8)
mask=smooth((Y-305)/13)*smooth((382-Y)/10)*smooth((X-le-9)/4)*smooth((ri-X-8)/4)*smooth((seam-Y-8)/5)*zone
# Hand-place curved compression marks; lighting is paired, not added line art.
def crease(cx,cy,length,angle,bend,break_at=None):
    x,y=X-cx,Y-cy
    u=np.cos(angle)*x+np.sin(angle)*y
    n=-np.sin(angle)*x+np.cos(angle)*y
    t=u/(length/2)
    v=n-bend*t*t
    taper=np.maximum(0,1-t*t)**2
    if break_at is not None:
        taper*=1-.88*np.exp(-.5*((u-break_at)/1.25)**2)
    glow=np.exp(-.5*((v+.86)/.79)**2)
    shade=np.exp(-.5*((v-.61)/.82)**2)
    return taper*(glow-.96*shade)

c1=crease(1079,331,21,-.57,.96)
c2=crease(1089,347,22,-.64,1.12,-2.5)
c3=crease(1083,356,11,-.38,-.55)
c4=crease(1095,365,14,-.27,.55,2)
variants=[('Original anclado',near_ref),('452 · Control',Image.fromarray(base))]
for label,form in [
    ('545 · Pliegue corto',17*c1),
    ('546 · Dos recorridos',16*c1+19*c2),
    ('547 · Remates perdidos',14*c1+19*c2+11*c3+9*c4),
]:
    change=mask*form
    arr=np.uint8(np.clip(np.rint(base.astype(float)+change[...,None]),0,255))
    assert np.array_equal(arr[~zone],base[~zone])
    assert np.any(arr!=base)
    print(label,int(np.count_nonzero(np.any(arr!=base,axis=-1))))
    variants.append((label,Image.fromarray(arr)))
crop=(1037,302,1126,399)
foot=(876,175,1310,434)
sheet=Image.new('RGB',(1260,820),'#f4ede3')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for i,(label,m) in enumerate(variants):
    x,y=i%3*420+10,i//3*410
    draw.text((x+12,y+7),label,fill='#38291f',font=font)
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        sheet.paste(q.crop(crop).resize((146,160)),(x+45+j*184,y+34))
    draw.text((x+250,y+197),'50 %',fill='#38291f',font=font)
    whole=aligned if i==0 else m
    sheet.paste(whole.crop(foot).resize((290,173)),(x+58,y+226))
sheet.save('PIE_CORREA_A_PLIEGUES_COMPRESION_COTEJO.jpg',quality=84,optimize=True)
