"""843 study: break one polished-looking path without repainting the silhouette."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from estudio_canales_ab import source

# Reference shows changes in width and direction of the leading edge, not
# an uninterrupted pale thread. The points are marks for the study's
# existing shape, never transfer or sample the reference raster.
CUTS=[
([(1024,268),(1031,267),(1046,281),(1058,287),(1065,296),(1055,299),(1045,290),(1035,282)], 1.0, .66),
([(1060,299),(1071,296),(1086,312),(1089,327),(1083,333),(1073,325),(1070,312)], 1.5, .99),
([(1070,331),(1080,330),(1092,338),(1099,350),(1103,360),(1096,367),(1088,361),(1083,346)], 1.6, .82),
]
PLANES=[
 ([(1033,267),(1042,270),(1056,280),(1061,284),(1057,288),(1051,286),(1040,280)], 1.05, 14),
 ([(1061,290),(1070,291),(1077,301),(1072,305),(1067,303),(1062,298)], 1.10, 11),
 ([(1074,306),(1089,311),(1095,322),(1091,329),(1083,323),(1078,318)], 2.45, -14),
 ([(1073,319),(1078,322),(1083,333),(1078,339),(1074,333),(1071,328)], 1.15, 11),
 ([(1083,348),(1088,345),(1096,348),(1100,357),(1095,361),(1089,359)], 1.32, 13),
 ([(1098,337),(1102,339),(1109,350),(1110,362),(1105,364),(1099,353)], 2.05, -11),
]
BSEAT=[
 ([(1088,284),(1098,285),(1103,294),(1102,302),(1110,308),(1103,313),(1092,308),(1084,300)],1.75,-19),
 ([(1112,291),(1125,292),(1136,298),(1141,305),(1131,304),(1116,298),(1111,299)],2.00,9),
 ([(1120,306),(1131,306),(1142,312),(1150,321),(1145,321),(1137,317),(1125,313)],1.15,-13),
 ([(1151,315),(1159,317),(1170,326),(1174,333),(1168,332),(1161,325),(1150,320)],1.25,8),
]

def field(size,poly,sigma):
    n=3
    im=Image.new('L',(size[0]*n,size[1]*n))
    ImageDraw.Draw(im).polygon([((x-876)*n,(y-175)*n) for x,y in poly],fill=255)
    w=gaussian_filter(np.asarray(im.resize(size,Image.Resampling.BOX),float)/255,sigma)
    return np.where(w>.012,w,0)

def main():
    helper,material,original,latest=sys.argv[1:5]
    g=source(helper,material,original)
    control,ref=g['base'],g['ref'];base=Image.open(latest).convert('RGB')
    a=np.asarray(base,dtype=float);b=np.asarray(control,dtype=float)
    A=g['A']>0;B=(g['B']>0)&~A
    assert np.array_equal(a[~(A|B)],b[~(A|B)])
    cut=np.maximum.reduce([field(base.size,p,s)*w for p,s,w in CUTS])*A
    # Cancel only the difference from 690 on portions of the imposed path.
    # Preserve 843's dark lower arch and the receiving planes.
    recover=cut[...,None]*(b-a)
    front=sum(field(base.size,p,s)*w for p,s,w in PLANES)*A
    seat=sum(field(base.size,p,s)*w for p,s,w in BSEAT)*B
    imgs=[]
    opts={845:(1,0,0),846:(0,1,0),847:(0,0,1),848:(1,1,0),849:(1,1,1),850:(.83,.72,.72)}
    for n,(c,f,e) in opts.items():
        t=a+c*recover+(f*front+e*seat)[...,None]*np.array([.97,1.,1.02])
        im=np.uint8(np.rint(np.clip(t,0,255)))
        d=np.any(im!=a,axis=-1)
        assert np.array_equal(im[~(A|B)],a[~(A|B)])
        print(n,int(d.sum()),int((d&A).sum()),int((d&B).sum()),
              round(float(np.median(im[A]@[.213,.715,.072])),2),round(float(np.median(im[B]@[.213,.715,.072])),2))
        imgs.append((str(n),Image.fromarray(im)))
    best=imgs[4][1];best.save('PIE_CLAROS_PERDIDOS_AB_ESTUDIO.png',optimize=True)
    assert len({i.tobytes() for _,i in imgs})==6
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    def crop(im,box):return im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(box)))
    obs=(1024,264,1176,365)
    grid=Image.new('RGB',(960,1130),'#f4ede3')
    items=[('Original',ref),('690',control),('843',base)]+imgs+[('849 / Original · 50 %',Image.blend(best,ref,.5))]
    for j,(label,im) in enumerate(items):
        x,y=j%3*320,j//3*282
        ImageDraw.Draw(grid).text((x+4,y+2),label,fill='#38291f',font=font)
        grid.paste(im.resize((311,186),Image.Resampling.LANCZOS),(x+4,y+21))
        grid.paste(crop(im,obs).resize((108,72),Image.Resampling.NEAREST),(x+4,y+208))
        grid.paste(crop(im,obs).resize((108,72),Image.Resampling.LANCZOS),(x+117,y+208))
    grid.save('PIE_CLAROS_PERDIDOS_AB_COTEJO.jpg',quality=90,optimize=True)
    red=np.asarray(base).copy();red[np.any(red!=np.asarray(best),axis=-1)]=[232,28,47]
    panel=Image.new('RGB',(912,366),'#f4ede3')
    for row,(tag,box) in enumerate([('A · borde del cuero / leather edge',(1028,270,1110,365)),('B · giro y asiento / turn and seat',(1081,279,1178,334))]):
        ImageDraw.Draw(panel).text((5,row*198+4),tag,fill='#38291f',font=font)
        for j,(label,im) in enumerate([('Original',ref),('843',base),('849',best),('Rojo / Red vs 843',Image.fromarray(red))]):
            ImageDraw.Draw(panel).text((j*228+5,row*198+26),label,fill='#38291f',font=font)
            q=crop(im,box)
            panel.paste(q.resize((q.width*3//2,q.height*3//2),Image.Resampling.NEAREST),(j*228,row*198+44))
    panel.save('PIE_CLAROS_PERDIDOS_AB_MICRORRECORTES.png',optimize=True)

if __name__=='__main__':main()
