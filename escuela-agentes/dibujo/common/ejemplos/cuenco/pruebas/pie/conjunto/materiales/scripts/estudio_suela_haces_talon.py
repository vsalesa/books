"""Paint individual heel bundles and diagnose B separately."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
p=Path(sys.argv[1]); argv=sys.argv
try:
    sys.argv=list(argv[1:12])
    s=p.read_text(); h={}
    exec(compile(s[:s.index('\nbest=int')],str(p),'exec'),h)
finally:
    sys.argv=argv
g=h['g']; raw=h['raw']
ref=h['ref']; base=h['base']; pre=h['V'][761]
A,B,C,D=[h[x] for x in ('A','B','C','D')]
rgb=np.asarray(pre,dtype=float); X,Y,wall,shelf,top,v=[g[k] for k in ('X','Y','wall','shelf','top','v')]
smooth=raw['smooth']
def crop(i,b):
    return i.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
bb=(1070,272,1190,350); hb=(1183,296,1302,361)
if '--inspect' in sys.argv:
    z=Image.new('RGB',(800,530),bg)
    for k,i in enumerate((ref,pre)):
        for j,b in enumerate((bb,hb)):
            t=crop(i,b).resize((360,(b[3]-b[1])*3))
            o=ImageDraw.Draw(t)
            for x in range((b[0]+9)//10*10,b[2],10):
                u=(x-b[0])*3;o.line((u,15,u,t.height),fill='#a48474',width=1);o.text((u,0),str(x),fill='#401818',font=font(10))
            for y in range((b[1]+4)//5*5,b[3],5):
                u=(y-b[1])*3;o.line((0,u,t.width,u),fill='#a48474',width=1);o.text((0,u),str(y),fill='#401818',font=font(10))
            z.paste(t,(k*400,j*255))
    z.save('inspection.png')
    raise SystemExit
# Each tuple defines endpoints and curvature of one bent cane bundle.
# v=0 is the sidewall's upper edge, v=1 its lower edge. These are
# tapering, non-periodic individual paint marks, not a texture overlay.
bundles=[(1190,1207,.25,.59,.63,.24,22),(1208,1225,.18,.45,.60,.21,26),
         (1228,1247,.25,.55,.72,.24,24),(1249,1272,.22,.46,.70,.23,28)]
def sv(a):return smooth(np.clip(a,0,1))
def pulse(d,s):return np.exp(-.5*(d/s)**2)
shade=np.zeros_like(Y); body=shade.copy(); filament=shade.copy(); bridge=shade.copy()
for j,(lo,hi,a,b,c,th,amount) in enumerate(bundles):
    t=np.clip((X-lo)/(hi-lo),0,1)
    w=sv((X-lo)/(3.6-j*.35))*sv((hi-X)/(2.2+j*.45))
    center=(1-t)**2*a+2*t*(1-t)*b+t*t*c
    thick=th*(.5+.58*np.sin(np.pi*t))
    q=(v-center)/np.maximum(.05,thick)
    body+=wall*w*amount*(.80*pulse(q+.26,.43)-.22*pulse(q-.35,.65))
    shadowend=sv((X-(hi-8.5))/7)
    shade+=wall*w*(-.78*amount*pulse(q-.68,.39)-.34*amount*shadowend*pulse(q+.03,.87))
    for k,f in enumerate((-.49,-.18,.19)):
        start=lo+1+k*1.6+(j%2)*2
        end=hi-[2.4,1.1,3.8][k]+(j%3)*.65
        wc=sv((X-start)/2.3)*sv((end-X)/2.5)
        filament+=wall*wc*(5.8*pulse(q-f,.075)-4*pulse(q-f-.15,.088))
    # A short exposed end reaches the next plane, not a whole bright hem.
    jx=lo+3.0+(j%2)*2
    bridge+=shelf*pulse(X-jx,2.1)*pulse(top-Y-(1.4+(j%2)*.8),1.2)*(12+2*j)
# Separate short toe lip: check whether one broken turn changes its
# reading without changing the continuous weave over the tip.
xf=sv((X-912)/7)*sv((957-X)/11)
toe=xf*(shelf*16*pulse(top-Y-(2.3+.04*(X-919)),1.9)
         -wall*(13*pulse(v-(.19+.10*pulse(X-944,8)),.10)))
cases={763:(1,0,0,0,0),764:(1,1,0,0,0),765:(1,1,1,1,0),
       766:(1,1,1,1,1),767:(1.25,1.45,1.6,1.2,1.15),768:(.80,1.16,.90,1.17,0)}
V={}
for n,(b,s,f,e,t) in cases.items():
    field=b*body+s*shade+f*filament+e*bridge+t*toe
    out=np.uint8(np.clip(np.rint(rgb+field[...,None]*np.array([1.028,1,.947])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((wall>0)|(shelf>0)))
    assert not np.any(ch&((A>0)|(B>0)|(C>0)|(D>0)))
    V[n]=Image.fromarray(out)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (shelf,wall)],
     [round(float(np.median(out[q>.7]@np.array([.213,.715,.072]))),1) for q in (shelf,wall,raw['A'],raw['B'],D)])
best=int(sys.argv[12]) if len(sys.argv)>12 else 766
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),pre,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
P='PIE_SANDALIA_HACES_TALON_'
tiles=[('Original',ref),('690',base),('761',pre)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
z=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):add(z,i,tag,(k%3)*420,(k//3)*270+30,420,236)
z.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,390),bg)
for row,(name,box) in enumerate([('Talón / Heel',hb),('Punta / Toe',(895,386,973,434))]):
    ImageDraw.Draw(m).text((12,row*195+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('761',pre),(str(best),im),('Rojo / Changes',red)]):
        add(m,crop(i,box),tag,k*220,row*195+51,220,133,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
# Two local semantic anchors: B first visible at A, and the tucked
# far turn of B. Mark study and reference separately, without warping.
# Lines are diagnostic traces; they are not pasted in the study image.
map_b={
 'Original': [(1103,307),(1175,339)],
 '761': [(1094,309),(1185,341)],
}
under_b={
 'Original': [(1103,307),(1118,313),(1135,319),(1153,326),(1175,339)],
 '761': [(1094,309),(1118,311),(1138,317),(1159,325),(1185,341)],
}
contact_b={
 'Original': [(1126,345),(1145,343),(1162,339),(1175,339)],
 '761': [(1126,348),(1145,343),(1162,337),(1185,330)],
}
z=Image.new('RGB',(960,363),bg)
for k,(lab,img) in enumerate((('Original',ref),('761',pre))):
    box=(1081,280,1196,352)
    q=crop(img,box).resize((460,288),Image.Resampling.BICUBIC)
    dr=ImageDraw.Draw(q)
    def xy(pts):return [((x-box[0])*4,(y-box[1])*4) for x,y in pts]
    dr.line(xy(under_b[lab]), fill='#ffe35c',width=3)
    dr.line(xy(contact_b[lab]), fill='#44dbdb',width=3)
    for t,(x,y) in enumerate(xy(map_b[lab]),1):
        dr.ellipse((x-5,y-5,x+5,y+5), fill='#e65170')
        dr.text((x-7,y-23),str(t),fill='#61102f',font=font(17))
    z.paste(q,(k*480+10,29))
    ImageDraw.Draw(z).text((k*480+10,4),lab,fill='#38291f',font=font(18))
ImageDraw.Draw(z).text((10,328),'Amarillo / Yellow: B     Cian / Cyan: apoyo / support     1: entra bajo A / tucks under A     2: retorno / return',fill='#38291f',font=font(15))
z.save(P+'MAPA_SOLAPE.png',optimize=True)
