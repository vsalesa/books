"""Geometry-only study for the distal F1/F2 contours; no reference pixels in the study."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator

O=(876,175)
S=4
BOX=(955,363,1061,402)
# Traced endpoints are visible only: the upward crop is a working window,
# never a claim about the hidden anatomy. F1 is the big toe on the right.
REF={
 'f1':[(1003,387),(1009,390),(1018,393),(1025,393),(1033,391),(1040,389),(1049,383)],
 'f2':[(971,386),(974,390),(980,392),(987,393),(993,392),(999,390),(1003,387)],
}
BASE={
 'f1':[(1005,387),(1010,389),(1018,390),(1025,389),(1034,388),(1041,386),(1049,383)],
 'f2':[(971,386),(977,390),(982,393),(987,394),(995,393),(1001,391),(1005,387)],
}
PLANS={
 811:{'f1':REF['f1'],'f2':BASE['f2']},
 812:{'f1':BASE['f1'],'f2':REF['f2']},
 813:REF,
 814:{'f1':[(1003,388),(1008,391),(1017,393),(1025,393),(1032,391),(1040,388),(1049,383)],
      'f2':[(971,386),(975,391),(981,393),(987,393),(994,391),(999,389),(1003,388)]},
}
def load_helper(source,original):
    p=Path(__file__).with_name('estudio_f1_f2_contactos.py')
    old=sys.argv
    try:
        sys.argv=[str(p),source,original]
        s=p.read_text();ns={}
        exec(compile(s[:s.index('\nbest=int')],str(p),'exec'),ns)
        return ns['base'],ns['ref']
    finally:
        sys.argv=old
def path(points):
    x,y=zip(*points)
    ax=np.linspace(x[0],x[-1],int((x[-1]-x[0])*S)+1)
    return list(zip(ax,PchipInterpolator(x,y)(ax)))
def co(pts):
    return [(round((x-O[0])*S),round((y-O[1])*S)) for x,y in pts]
def crop(im):
    x,y,a,b=BOX
    return im.crop((x-O[0],y-O[1],a-O[0],b-O[1]))
def label(m,t,x,y):
    ImageDraw.Draw(m).text((x+3,y-17),t,fill='#38291f',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14))
def draw(im,arcs,solid=False):
    v=im.convert('RGBA').resize((im.width*S,im.height*S))
    layer=Image.new('RGBA',v.size); d=ImageDraw.Draw(layer)
    colors={'f1':(38,193,240,255),'f2':(250,204,44,255)}
    for k,p in arcs.items():
        arc=path(p)
        if solid:
            d.polygon(co(arc+[(arc[-1][0],379),(arc[0][0],379)]),fill=(*colors[k][:3],75))
        d.line(co(arc),fill=colors[k],width=5)
    return Image.alpha_composite(v,layer).convert('RGB').resize(im.size,Image.Resampling.LANCZOS)
def planes(size,arcs):
    width,height=size
    lay=Image.new('RGB',(width*S,height*S),'#ece6dd'); d=ImageDraw.Draw(lay)
    arc1=path(arcs['f1']); arc2=path(arcs['f2'])
    # Shared contact region but independent curves; no colors taken from the reference.
    d.polygon(co([(971,398),(1049,398),(1049,383)]+arc1[::-1]+arc2[::-1]+[(971,386)]),fill='#aa805b')
    for arc,fill in [(arc1,'#b1d5e0'),(arc2,'#ead3a2')]:
        d.polygon(co(arc+[(arc[-1][0],376),(arc[0][0],376)]),fill=fill)
        d.line(co(arc),fill='#403937',width=4)
    return lay.resize(size,Image.Resampling.LANCZOS)
def main():
    base,ref=load_helper(*sys.argv[1:3])
    grid=Image.new('RGB',(1200,930),'#f4ede3')
    items=[('Original',draw(ref,REF)),('690',draw(base,BASE)),('50 %',draw(Image.blend(ref,base,.5),REF))]
    items += [(str(n),draw(base,a,True)) for n,a in PLANS.items()]
    for idx,(t,i) in enumerate(items):
        x,y=idx%3*400,idx//3*310
        label(grid,t,x,y+22);grid.paste(i.resize((290,173),Image.Resampling.LANCZOS),(x,y+22))
        grid.paste(crop(i).resize((384,105)),(x,y+201))
    grid.save('PIE_F1_F2_ARCOS_COTEJO.jpg',quality=90,optimize=True)
    m=Image.new('RGB',(960,380),'#f4ede3')
    for j,(n,a) in enumerate(PLANS.items()):
        x,y=j%2*480,j//2*190
        label(m,str(n),x,y+25)
        m.paste(crop(planes(base.size,a)).resize((466,160)),(x,y+25))
    m.save('PIE_F1_F2_ARCOS_PLANOS.png',optimize=True)
    for k,a in PLANS.items():
        assert all(np.isfinite(path(p)).all() for p in a.values())
        print(k, 'F1/F2 endpoints', (a['f1'][0],a['f2'][-1]))
if __name__=='__main__':main()
