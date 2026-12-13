"""Rebuild the inner return of study strap A using manually observed marks."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
exec(src.read_text().split(chr(10)+'panel=')[0])
B=np.array(panels[3][1])
xs=[934,943,956,970,985,998,1010,1022,1035,1045]
old_lo=c(xs,[319,314,307,302,298,298,298,301,302,305],X)
target=c(xs,[320,317,320,317,312,305,300,301,302,305],X)
scope=(X>=934)&(X<=1045)&(Y>=290)&(Y<=326)
h=target-old_lo
w=smooth((X-934)/17)*smooth((1045-X)/19)
f=[]
for n,label,amount,recess in [
    (463,'Cara interior continua',.65,0),
    (464,'Retorno más bajo',1.,0),
    (465,'Retorno y claro del hueco',1.,.50)]:
    lo=old_lo+amount*w*h
    blend=smooth((Y-(old_lo-9))/7)*smooth((lo+.8-Y)/2.5)*w*scope
    t=np.clip((Y-(old_lo-9))/np.maximum(1,lo-(old_lo-9)),0,1)
    sy=old_lo-8+5.9*t
    cc=np.stack([map_coordinates(B[...,j].astype(float),[sy,X],order=1,mode='nearest') for j in range(3)],axis=-1)
    cc+=(-12*t**1.5+1.4*grain)[...,None]
    F=B*(1-blend[...,None])+cc*blend[...,None]
    # One softly graded pocket inside the same side face; not a new outline.
    pocket=smooth((Y-old_lo)/2)*smooth((lo-2-Y)/2)*g(977,309,27,6,-.24)*scope*w
    F+=(recess*41*pocket)[...,None]
    F=np.uint8(np.clip(np.rint(F),0,255))
    assert np.array_equal(F[~scope],B[~scope]) and np.any(F!=B)
    print(n,np.sum(np.any(F!=B,axis=-1)))
    f.append((str(n)+' · '+label,Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate([('Original',aligned),('452 · control',Image.fromarray(B)),*f]):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(aligned,m,.5)]):
        panel.paste(q.crop((912,261,1050,342)).resize((218,128)),(x+45,y+22+j*130))
    panel.paste(m.crop((876,175,1310,434)).resize((210,125)),(x+13,y+291))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_PLIEGUE_INTERIOR_COTEJO.jpg',quality=84,optimize=True)
