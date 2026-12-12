"""Per-object, 50% alpha with local similarity registration (never perspective warp)."""
from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import sys
desk=Image.open(sys.argv[1]).convert('RGB')
# Key, captured reference, reference crop, optional object mask, homologous anchors,
# study crop and homologous anchors. Reference coordinates use the supplied resolutions.
cases=[
 ('1 · Platillo y vástago','met1293.jpg',(96,105,384,549),[(192,110),(279,110),(278,132),(264,137),(264,282),(345,297),(347,323),(280,345),(299,419),(350,447),(379,493),(360,530),(258,548),(144,533),(98,505),(125,465),(185,439),(212,408),(215,343),(129,327),(129,307),(151,289),(212,282),(211,130)],[(129,313),(345,313)],(520,305,752,675),[(556,430),(714,430)]),
 ('2 · Vela','vela.jpg',(36,154,518,196),[(39,182),(41,167),(61,159),(495,165),(515,171),(514,193),(390,187),(59,190)],[(57,173),(499,179)],(596,139,676,336),[(635,155),(635,324)]),
 ('3 · Tintero','met4424.jpg',(134,124,453,383),[(143,169),(193,139),(240,129),(367,134),(427,169),(448,191),(437,290),(412,332),(361,353),(354,375),(328,380),(305,357),(242,357),(221,373),(197,371),(178,351),(148,318),(144,288)],[(225,177),(330,180)],(704,557,936,736),[(785,610),(847,610)]),
 ('4 · Pluma','claesz.jpg',(228,321,544,447),[(228,441),(307,420),(373,380),(424,363),(468,344),(512,325),(538,323),(532,350),(506,373),(446,391),(324,436),(228,447)],[(238,442),(527,333)],(800,452,933,619),[(819,610),(907,469)]),
 ('5 · Libro (canto)','claesz.jpg',(207,390,602,492),[(217,393),(305,395),(465,438),(556,413),(592,395),(597,441),(569,463),(467,488),(222,427)],[(222,408),(470,460)],(145,536,532,692),[(181,638),(435,675)]),
 ('6 · Paño','met437989.jpg',(14,337,353,497),[(16,362),(55,351),(85,367),(139,393),(193,419),(250,437),(357,435),(354,496),(103,496),(46,462),(10,412)],[(55,362),(253,435)],(0,693,552,820),[(22,727),(380,788)]),
 ('7 · Mesa (tono, no veta)','met437989.jpg',(378,425,586,493),None,[(388,454),(580,454)],(537,686,1096,782),[(573,751),(1062,750)]),
]
def pack(file,box,poly):
    im=Image.open(file).convert('RGBA')
    mask=Image.new('L',im.size,0)
    d=ImageDraw.Draw(mask)
    if poly: d.polygon(poly,fill=255)
    else: d.rectangle(box,fill=255)
    im.putalpha(mask)
    return im
def bounded(im,sz=(300,187),bg='#ede6da'):
    out=Image.new('RGB',sz,bg)
    im=im.copy();im.thumbnail(sz,Image.Resampling.LANCZOS)
    out.paste(im,((sz[0]-im.width)//2,(sz[1]-im.height)//2),im if im.mode=='RGBA' else None)
    return out
def register(src,sp,dp,sz):
    a,b=map(lambda p: complex(*p),sp); c,d=map(lambda p: complex(*p),dp)
    z=(b-a)/(d-c); t=a-z*c
    return src.transform(sz,Image.Transform.AFFINE,(z.real,-z.imag,t.real,z.imag,z.real,t.imag),resample=Image.Resampling.BICUBIC)
w,row=946,221
out=Image.new('RGB',(w,53+row*len(cases)),'#f4ede3')
d=ImageDraw.Draw(out)
font=lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
d.text((12,8),'Bodegón de escritorio · superposición por objeto',fill='#33241c',font=font(22))
for i,(name,file,sbox,poly,sa,box,da) in enumerate(cases):
    y=46+i*row
    ref=pack(file,sbox,poly)
    assert all(0<=pt[0]<ref.width and 0<=pt[1]<ref.height for pt in sa)
    sw=desk.crop(box)
    dp=[(x-box[0],y1-box[1]) for x,y1 in da]
    proj=register(ref,sa,dp,sw.size)
    alpha=proj.getchannel('A')
    assert alpha.getbbox() is not None
    proj.putalpha(alpha.point(lambda t:t//2))
    blend=Image.alpha_composite(sw.convert('RGBA'),proj).convert('RGB')
    d.text((12,y),name,fill='#38291f',font=font(17))
    for j,(label,im) in enumerate((('Estudio',sw),('Referencia encima · 50 %',blend),('Referencia aislada',ref.crop(sbox)))):
        x=12+j*310
        d.text((x+1,y+25),label,fill='#504335',font=font(13))
        out.paste(bounded(im,sz=(300,165)),(x,y+44))
out.save(sys.argv[2],quality=85,optimize=True)
