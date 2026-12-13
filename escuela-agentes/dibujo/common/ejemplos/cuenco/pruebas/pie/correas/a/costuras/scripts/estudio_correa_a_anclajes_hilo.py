"""Generate one localized stitch-attachment study on the 452 control.

Run in the temporary workspace populated with the pie-correas group:
  python /path/to/estudio_correa_a_anclajes_hilo.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
"""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split(chr(10)+'panel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.array(panels[3][1])
right=oldright+.88*add
h=stitch-Y
allowed=(Y>=359)&(Y<=394)&(X>left+.65)&(X<right-2)&(h>1.5)
# Separate in-and-out pairs, not holes along an imposed continuous seam.
# Anchor positions are authored on the study after inspecting the clean reference.
groups=[
 ((1064.7,366.1),(1067.6,369.3),[(1064.7,366.1),(1066.4,366.6),(1067.1,367.7),(1067.6,369.3)],1.00),
 ((1062.9,376.5),(1066.7,381.0),[(1062.9,376.5),(1064.8,377.2),(1065.8,378.7),(1066.7,381.0)],.82),
 ((1058.7,385.3),(1061.7,387.9),[(1058.7,385.3),(1060.7,386.0),(1061.4,386.6),(1061.7,387.9)],.70)]
tail=[[(1066.4,379.5),(1066.8,381.0),(1065.9,382.6),(1065.2,383.5)],
      [(1061.3,386.9),(1062.6,387.4),(1063.5,387.4),(1064.3,387.8)]]
box=(1049,360,1078,397); scale=6
def layer(vec,fray):
    can=Image.new('RGBA',((box[2]-box[0])*scale,(box[3]-box[1])*scale)); d=ImageDraw.Draw(can)
    def point(p,dx=0.,dy=0.):
        return (round((p[0]-box[0]+dx)*scale),round((p[1]-box[1]+dy)*scale))
    def path(seq,dx=0.,dy=0.):
        return [point(p,dx,dy) for p in seq]
    for a,z,seq,m in groups:
        for index,p in enumerate([a,z]):
            x,y=point(p)
            w=(2.6+index*.8)*m
            d.ellipse((round(x-w-2),round(y-w+1),round(x+w+2),round(y+w+4)),fill=(53,43,38,86))
            d.ellipse((round(x-w),round(y-w),round(x+w),round(y+w)),fill=(47,39,34,170))
            d.line([(round(x-w-1),round(y+w+1)),(round(x+1),round(y+w+2))],fill=(144,129,111,118),width=2)
        if vec:
            d.line(path(seq,.43,.67),fill=(43,33,27,132),width=round(4*m),joint='curve')
            d.line(path(seq),fill=(142,125,106,210),width=round(4.5*m),joint='curve')
            d.line(path(seq[1:3],-.14,-.17),fill=(194,178,150,173),width=2,joint='curve')
    if fray:
        for i,seq in enumerate(tail):
            d.line(path(seq,.42,.49),fill=(47,37,29,116),width=3,joint='curve')
            for j in range(len(seq)-1):
                d.line(path(seq[j:j+2]),fill=(183,166,141,175-36*j),width=max(1,4-j),joint='curve')
    bits=np.array(can.resize((box[2]-box[0],box[3]-box[1]),Image.Resampling.LANCZOS))
    bits[...,3]*=allowed[box[1]:box[3],box[0]:box[2]]
    return Image.fromarray(bits)
comp=[('Original anclado',near_ref),('452 · control',Image.fromarray(B))]
for n,t,vec,fray in [(473,'Perforaciones y asiento',False,False),(474,'Arco entre dos raíces',True,False),
                       (475,'Hebras cortas ancladas',True,True)]:
    ft=layer(vec,fray)
    F=Image.fromarray(B);F.paste(ft,box[:2],ft)
    changed=np.any(np.array(F)!=B,axis=-1)
    assert changed.any() and not changed[~allowed].any()
    print(n,int(changed.sum()))
    comp.append((str(n)+' · '+t,F))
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
dest=Path('pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_ANCLAJES_HILO_COTEJO.jpg')
dest.parent.mkdir(parents=True,exist_ok=True)
panel.save(dest,quality=84,optimize=True)
