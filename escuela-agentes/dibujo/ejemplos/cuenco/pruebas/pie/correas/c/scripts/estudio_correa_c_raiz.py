"""Rebuild the small ankle return at the visible flank; no reference pigment enters the study."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Independently registered view')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy();study.paste(p,(922,281),p)
c0,c1=complex(1123,189),complex(1242,217)
r0,r1=complex(1109,189),complex(1233,226)
z=(r1-r0)/(c1-c0);off=r0-z*c0
ref=aligned.transform(study.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),resample=Image.Resampling.BICUBIC)
A=np.array(study);rng=np.random.default_rng(358)
from scipy.ndimage import map_coordinates
rows=[191,195,201,207,214,220,226,231]
def cb(v):return PchipInterpolator(rows,v)(np.clip(Y,rows[0],rows[-1]))
outer=cb([1124,1126,1124,1121,1116,1110,1103,1092])
inner=cb([1129,1133,1131,1128,1124,1119,1111,1097])
roi=(X>=1091)&(X<=1136)&(Y>=191)&(Y<=231)
out=[('Referencia anclada',ref),('312 · control',study)]
for n,name,h,l,length in [(358,'abraza la silueta',0,0,231),(359,'canto algo más detrás',-2,-1,229),(360,'avanza sobre el lado visto',.5,2,229),(361,'raíz ancha, salida corta',-1,2.5,223),(362,'retorno con raíz oculta',0,1.3,231)]:
    w=(inner+l)-(outer+h);u=np.clip((X-outer-h)/w,0,1)
    v=smooth((X-outer-h+.55)/1.35)*smooth((inner+l-X+.25)/1.5)
    v*=smooth((Y-(191+.30*(X-1123)))/3)*smooth((length-Y)/5)*roi
    # Draw with mapped stock from the existing visible leather; use none of the reference pixels.
    ix=1134+(Y-191)*.49; iy=184+(ix-1134)*.26+u*5
    stock=np.stack([map_coordinates(A[...,j].astype(float),[iy,ix],order=1,mode='nearest') for j in range(3)],axis=-1)
    stock+=(-8+12*np.sin(u*np.pi)+rng.normal(size=u.shape)*1.5)[...,None]
    work=A.astype(float)
    if n==362:
        # Keep the new root under C and remove only the diagonal ghost from the earlier study.
        v=np.maximum(v, smooth((X-outer+1.4)/1.35)*smooth((inner+1.3-X)/1.3)*smooth((195.2-Y)/2.8)*roi)
        ghost=cb([1137,1136,1130,1124,1116,1110,1103,1092])
        sup=smooth((Y-193)/3)*smooth((215-Y)/6)*np.exp(-.5*((X-ghost)/1.45)**2)*roi
        skin=np.stack([map_coordinates(work[...,j],[Y,X+5],order=1,mode='nearest') for j in range(3)],axis=-1)
        work=work*(1-sup[...,None])+skin*sup[...,None]
    F=np.uint8(np.clip(np.rint(work*(1-v[...,None])+stock*v[...,None]),0,255))
    assert np.array_equal(A[~roi],F[~roi])
    dy,dx=np.where(np.any(F!=A,axis=-1));print(n,len(dx),(dx.min(),dy.min(),dx.max(),dy.max()))
    out.append((f'{n} · {name}',Image.fromarray(F)))
# 362 holds the geometry fixed below the junction. Replace the old diagonal, not paint over it.
control=np.array(out[-1][1]); raw=A.astype(float)
plane=.299*raw[...,0]+.587*raw[...,1]+.114*raw[...,2]
def interp(xs,ys,axis): return PchipInterpolator(xs,ys)(np.clip(axis,xs[0],xs[-1]))
root_hi=interp([187,191,195,199,205,209],[1124,1122,1122,1120,1117,1114],Y)
root_lo=interp([187,191,195,199,205,209],[1130,1131,1132,1130,1129,1126],Y)
ghostx=interp([197,201,206,214,220,225],[1143,1141,1136,1128,1122,1116],Y)
copy=lambda arr,vx,vy:np.stack([map_coordinates(arr[...,c].astype(float),[vy,vx],order=1,mode='nearest') for c in range(3)],axis=-1)
ghost_area=(X>=1114)&(X<=1147)&(Y>=197)&(Y<=225)
g=ghost_area*np.exp(-.5*((X-ghostx)/1.8)**2)*smooth((Y-197)/4)*smooth((225-Y)/6)
skin=.52*copy(raw,X+5,Y)+.48*copy(raw,X+8,Y+1)
local=(X>=1114)&(X<=1147)&(Y>=187)&(Y<=225)
retained_region=np.any(control!=A,axis=-1)|local
out=[('Referencia anclada',ref),('312 · control',study),('362 · junta abierta',Image.fromarray(control))]
for n,name,h,l,k,ea in [(363,'encuentro estrecho',0,-2,.82,0),(364,'encuentro continuo',-1,0,1.0,1),(365,'encuentro con canto suave',-.4,.7,.87,.94)]:
    # Underlap deliberately overlaps the strip in geometry; dark old strip pixels take precedence.
    w=smooth((X-(root_hi+h))/.95)*smooth((root_lo+l-X)/1.48)
    occlusion=smooth((plane-157)/32)
    w*=smooth((208-Y)/8)*smooth((Y-186)/2.5)*occlusion*local
    xi=1135+(Y-190)*.17; yi=184+np.clip((X-root_hi)*.45,0,5)
    src=copy(raw,xi,yi)
    src+=((-13 if n==364 else -7)+3*np.sin((X-root_hi)*.62))[...,None]
    repl=control*(1-(ea*g)[...,None])+skin*(ea*g)[...,None]
    f=np.uint8(np.clip(np.rint(repl*(1-(k*w)[...,None])+src*(k*w)[...,None]),0,255))
    assert np.array_equal(A[~retained_region],f[~retained_region])
    dy,dx=np.where(np.any(f!=control,axis=-1));print(n,len(dx),(dx.min(),dy.min(),dx.max(),dy.max()))
    out.append((f'{n} · {name}',Image.fromarray(f)))
im=Image.new('RGB',(960,790),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*320+7,i//3*395+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate([m,Image.blend(ref,m,.5)]):
        im.paste(q.crop((1087,177,1167,237)).resize((220,111)),(x+42,y+20+j*112))
    mfoot=(aligned if i==0 else m)
    im.paste(mfoot.crop((876,175,1310,434)).resize((180,106)),(x+60,y+248))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));im.paste(q,(x+109,y+354))
im.save('PIE_CORREA_C_RAIZ_COTEJO.jpg',quality=78,optimize=True)
# Keep only the geometry candidate, separate from master and from the baseline assembly.
best=out[-1][1];best_arr=np.array(best);diff=np.any(best_arr!=A,axis=-1)
dy,dx=np.where(diff);L,T,R,B=dx.min(),dy.min(),dx.max()+1,dy.max()+1
alpha=np.uint8(diff)*255
layer=Image.fromarray(np.dstack((best_arr,alpha))).crop((L,T,R,B))
layer.save('PIE_CORREA_C_RAIZ_CAPA.png')
rebuild=study.copy();rebuild.paste(layer,(L,T),layer);assert np.array_equal(np.array(rebuild),best_arr)
print('Layer',L,T,R-L,B-T,len(dx))
delivery=Image.new('RGB',(960,610),'#f4ede3')
d=ImageDraw.Draw(delivery)
for i,(label,m) in enumerate([('Original',ref),('Anterior · 312',study),('Candidata · 365',best)]):
    x=i*320+7
    d.text((x+44,10),label,font=f,fill='#38291f')
    delivery.paste(m.crop((1087,177,1167,237)).resize((235,176)),(x+34,34))
    foot=aligned if i==0 else m
    delivery.paste(foot.crop((876,175,1310,434)).resize((295,176)),(x,222))
    scene=(r if i==0 else m).copy();scene.thumbnail((270,137))
    delivery.paste(scene,(x+13,419))
d.text((42,578),'Estudio del retorno C, en el tobillo. La correa A, en el empeine, no cambia.',font=f,fill='#38291f')
delivery.save('PIE_CORREA_C_RAIZ_SELECCION.jpg',quality=84,optimize=True)
