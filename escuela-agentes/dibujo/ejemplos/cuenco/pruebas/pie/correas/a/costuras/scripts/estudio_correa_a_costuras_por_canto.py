"""Trace each visible seam on the 452 study. Run from the example root.

python pruebas/pie/correas/a/costuras/scripts/estudio_correa_a_costuras_por_canto.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
"""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split(chr(10)+'panel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.array(panels[3][1])
right=oldright+.88*add
h=stitch-Y
allowed=(Y>=340)&(Y<=394)&(X>left)&(X<right)&(h>1.3)
# Distinct sequences read in the clean crop. y, inward distance, twist, length.
# The lateral side has fewer confidently visible marks: no invented continuation.
inner=[(345,5.3,-1.7,2.7),(350.9,5.5,.4,3.8),(358.4,6.6,-.4,2.9),
       (363.5,6.1,-.9,2.3),(369.7,4.6,-1.4,3.0),(375.4,5.2,.35,3.6),
       (380.8,5.9,-1.3,4.4),(387.4,5.2,-1.9,2.9)]
outer=[(349.1,6.6,.24,2.1),(355.6,6.1,.64,3.2),(366.3,5.4,.48,2.4),
       (379.5,6.4,.74,2.2)]
box=(1036,338,1119,398); S=5
def add_edge(canvas,rows,edge,side):
    d=ImageDraw.Draw(canvas)
    for i,(y,v,slope,length) in enumerate(rows):
        yi=round(y)
        x=float(edge[yi,0])+side*v
        dist=length*.41
        pts=[(x-slope,y-dist),(x-.34*side,y-.34),(x+slope+.32*side,y+length*.64)]
        def conv(dx,dy):
            return [(round((lx-box[0]+dx)*S),round((ly-box[1]+dy)*S)) for lx,ly in pts]
        d.ellipse((round((pts[0][0]-box[0]-.67)*S),round((pts[0][1]-box[1]-.49)*S),
                   round((pts[0][0]-box[0]+.63)*S),round((pts[0][1]-box[1]+.53)*S)),fill=(39,30,26,145))
        d.line(conv(.44,.55),fill=(43,34,28,125),width=4,joint='curve')
        lit=150+i%3*13 if side==1 else 120+i%2*12
        d.line(conv(0,0),fill=(lit+12,lit,lit-18,141+i%3*9),width=4 if side==1 else 3,joint='curve')
        if side==1 and i in {1,4,6}:
            q=conv(-.19,-.24)
            d.line(q[:2],fill=(194,178,154,140),width=2,joint='curve')
def compose(use_inner,use_outer):
    cv=Image.new('RGBA',((box[2]-box[0])*S,(box[3]-box[1])*S))
    if use_inner:add_edge(cv,inner,left,1)
    if use_outer:add_edge(cv,outer,right,-1)
    rgb=Image.fromarray(B)
    cord=cv.resize((box[2]-box[0],box[3]-box[1]),Image.Resampling.LANCZOS)
    bits=np.array(cord)
    bits[...,3]*=allowed[box[1]:box[3],box[0]:box[2]]
    cord=Image.fromarray(bits)
    rgb.paste(cord,box[:2],cord)
    out=np.asarray(rgb)
    assert np.array_equal(out[~allowed],B[~allowed]) and np.any(out!=B)
    return rgb
comp=[('Original anclado',near_ref),('452 · control',Image.fromarray(B))]
for n,t,i,o in [(470,'Canto hacia los dedos',True,False),(471,'Canto exterior visible',False,True),
                (472,'Ambos cantos sin unir',True,True)]:
    F=compose(i,o)
    print(n,int(np.sum(np.any(np.array(F)!=B,axis=-1))))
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
panel.save('pruebas/pie/correas/a/costuras/imagenes/PIE_CORREA_A_COSTURAS_POR_CANTO_COTEJO.jpg',quality=84,optimize=True)
