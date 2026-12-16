"""Measure dense edge paths and their tangent jumps, never rerender the study.
python tangentes_1001.py original.png SELECCION_999_ESTUDIO.png PERFILES_1001_ESTUDIO.png OUT
"""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from lote_perfiles_1001 import read_ref,JOBS
# Shared guides may disagree with any image. Distances are scan-axis projections.
G={
 'A1':('y',range(921,950),[(921,329),(930,324),(940,317),(949,313)],7,1),
 'A3':('x',range(326,358),[(326,1057),(340,1060),(357,1063)],9,-1),
 'A4':('x',range(351,372),[(351,1118),(361,1118),(371,1114)],7,1),
 'B3':('y',range(1137,1154),[(1137,322),(1145,327),(1153,332)],6,1),
 'B4':('y',range(1187,1205),[(1187,354),(1194,352),(1204,347)],7,1),
 'C4':('x',range(198,223),[(198,1276),(209,1277),(222,1269)],9,1),
 'D1':('x',range(257,278),[(257,1284),(268,1290),(277,1293)],8,1),
 'D3':('x',range(301,323),[(301,1275),(311,1274),(322,1267)],7,-1),
}
def row(p,axis,s,c,r,sign):
    lo=int(round(c))-r;hi=lo+2*r+1;off=lo-4
    if axis=='x':v=np.median(p[s-176:s-173,off-876:hi+4-876],axis=0)
    else:v=np.median(p[off-175:hi+4-175,s-877:s-874],axis=1)
    z=[]
    for sig in (.85,1.30):
        g=sign*np.gradient(gaussian_filter1d(v,sig))
        ids=sorted((int(i) for i in find_peaks(g)[0] if lo<=off+i<hi and g[i]>=4.25),key=lambda j:-g[j])
        if not ids:return None
        if len(ids)>1 and g[ids[1]]>=.80*g[ids[0]]:return None
        j=ids[0];den=g[j-1]-2*g[j]+g[j+1]
        z.append(off+j+float(np.clip(.5*(g[j-1]-g[j+1])/den,-.5,.5)) if den<-.001 else float(off+j))
    if abs(z[0]-z[1])>1.5:return None
    return float(np.mean(z))
def bend(q,i):
    # Both four-pixel secants must have their direct station sequence present.
    if i<4 or i+4>=len(q) or any(t is None for t in q[i-4:i+5]):return None
    a=np.degrees(np.arctan((q[i]-q[i-4])/4))
    b=np.degrees(np.arctan((q[i+4]-q[i])/4))
    return float(b-a)
def run(ref,base,candidate,dest):
    d=Path(dest);d.mkdir(exist_ok=True,parents=True)
    ims=[read_ref(ref),Image.open(base).convert('RGB'),Image.open(candidate).convert('RGB')]
    assert all(im.size==(434,259) for im in ims)
    planes=[np.asarray(z.convert('L'),dtype=float) for z in ims]
    rec={}
    with (d/'tangentes_1001.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','axis','station','peak_ref','peak_999','peak_1001','turn_ref_deg','turn_999_deg','turn_1001_deg','excess_turn_abs_error_deg'])
        for k,(axis,S,knots,r,sign) in G.items():
            cs=np.interp(list(S),*zip(*knots));q=[[row(p,axis,s,c,r,sign) for s,c in zip(S,cs)] for p in planes]
            zz=[]
            for j,s in enumerate(S):
                t=[bend(qq,j) for qq in q]
                ex=abs(t[2]-t[0])-abs(t[1]-t[0]) if None not in t else None
                xyz=[qq[j] for qq in q]
                rowfmt=lambda z:[round(f,2) if f is not None else '' for f in z]
                w.writerow([k,axis,s,*rowfmt(xyz),*rowfmt(t),*rowfmt([ex])])
                zz.append((s,xyz,t,ex))
            rec[k]=zz
            cmp=[(s,round(ex,1)) for s,_,_,ex in zz if ex is not None]
            print(k,'triples',sum(all(i is not None for i in v) for _,v,_,__ in zz),'turns',len(cmp),'worst',max(cmp,key=lambda a:a[1],default=None),'extra >=12',sum(n>=12 for _,n in cmp))
    comparisons=Image.new('RGB',(924,842),'#f4f0e9')
    g=ImageDraw.Draw(comparisons);font=ImageFont.truetype('DejaVuSans.ttf',14)
    g.text((8,5),'Tracked tonal edges · cyan original · blue 999 · yellow 1001 · orange: additional turn error ≥ 12°',font=font,fill='#232323')
    for j,k in enumerate(G):
        l,t,r,u=JOBS[k][0]
        l,t,r,u=max(876,l-5),max(175,t-5),min(1310,r+6),min(434,u+6)
        for z,im in enumerate((*ims,Image.blend(ims[0],ims[2],.5))):
            X=8+(j%2)*460+113*z;Y=28+(j//2)*197
            pix=im.crop((l-876,t-175,r-876,u-175)).resize(((r-l)*2,(u-t)*2),Image.Resampling.NEAREST)
            q=ImageDraw.Draw(pix)
            for s,coords,_,ex in rec[k]:
                for n,p in enumerate(coords):
                    if p is None or z not in (n,3):continue
                    axis=G[k][0]
                    xx,yy=(p,s) if axis=='x' else (s,p)
                    xx,yy=2*(xx-l),2*(yy-t)
                    c=('cyan','#4d8dfe','yellow')[n] if ex is None or ex<12 or n!=2 else '#ff733a'
                    q.ellipse((xx-1,yy-1,xx+1,yy+1),outline=c)
            comparisons.paste(pix,(X,Y+20));g.text((X,Y),k+' '+('original','999','1001','overlay')[z],font=font,fill='black')
    comparisons.save(d/'TANGENTES_1001.jpg',quality=78,optimize=True)
if __name__=='__main__':run(*sys.argv[1:])
