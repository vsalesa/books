"""Boceto anatómico a línea y cotejo al mismo tamaño. No transfiere píxeles de la referencia al boceto.
Uso: python boceto_cinco_dedos.py original.png CUENCO_MONTAJE_SEPIA.ora
"""
from sys import argv
from zipfile import ZipFile
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont

CROP=(886,313,1060,413)
S=6
W,H=(CROP[2]-CROP[0])*S,(CROP[3]-CROP[1])*S

# Digit order is from the broad toe on the left to the confirmed little toe.
# Cubics are drawn manually after studying each partial contour, not warped
# from the previous montage. Short open ends are intentional occlusions.
digits=[
    { 'edge': [(925,322),(916,329),(912,335),(907,339),(902,342),(898,348),(899,352),(899,359),(905,364),(915,366)],
      'nail': [(904,342),(909,341),(918,345),(921,348),(919,351),(916,353),(914,355),(910,354),(905,351),(903,349)],
      'folds': [[(918,334),(920,334),(923,336),(924,337)]] },
    { 'edge': [(959,313),(952,318),(938,328),(930,338),(924,346),(920,353),(918,361),(917,364),(917,367),(918,370),(924,381),(935,383),(941,381)],
      'nail': [(920,360),(923,357),(927,355),(930,357),(932,359),(936,362),(938,365),(936,368),(934,371),(931,372),(928,371),(924,368),(921,367)],
      'folds': [[(929,345),(932,344),(936,345),(939,347)],[(935,341),(936.5,340.8),(938.7,341.4),(940,342.5)]] },
    { 'edge': [(989,321),(981,325),(973,331),(966,341),(957,351),(950,359),(945,368),(942,374),(941,378),(942,382),(950,390),(960,392),(974,390)],
      'nail': [(947, 371), (950, 367), (954, 364), (958, 367), (961, 368), (965, 371), (965, 375), (963, 379), (959, 379), (956, 379), (952, 378), (949, 375), (946, 375)],
      'folds': [[(955.8,355.8),(957.7,355.9),(960,357.2),(962,359.4)],[(958.2,352.1),(959.0,352.2),(959.6,352.8),(960.4,353.4)]] },
    { 'edge': [(1020,324),(1010,327),(1002,334),(991,345),(984,353),(982,359),(977,368),(972,376),(971,382),(973,389),(979,396),(991,396),(1003,390)],
      'nail': [(973,379),(976,375),(980,372),(984,374),(987,376),(991,379),(991,382),(990,385),(987,387),(984,387),(980,385),(975,383),(973,382)],
      'folds': [[(980,363),(983,362.9),(988,364.6),(991,367)],[(985,358.5),(987.5,358.7),(989.3,359.8),(991,361.4)],[(981.3,366.7),(983,366.6),(984.5,367),(986.1,368.2)]] },
    { 'edge': [(1053,336),(1044,340),(1034,346),(1024,354),(1017,360),(1013,368),(1009,376),(1006,381),(1004,387),(1005,390),(1010,398),(1038,394),(1045,386)],
      'nail': [(1010,381),(1012,378),(1014,377),(1016,378),(1018,380),(1020,382),(1019,384),(1018,386),(1015,386),(1013,385),(1011,384),(1010,383),(1010,382)],
      'folds': [[(1018,368),(1020.4,367.7),(1022.7,368.6),(1024.1,369.8)],[(1022.4,365.5),(1023.7,365.4),(1024.8,365.8),(1026.5,366.8)]] },
]
# Shared outline for construction and the applied candidate, from left to right.
# Pads narrow obliquely as they approach the support; no uniform scaling.
footprint=[(897,338),(900,338),(904,337),(907,339),
           (902,345),(902,352),(903,357),(904,363),(911,369),(918,370),
           (922,378),(930,383),(942,382),
           (947,389),(960,393),(973,389),
           (978,394),(984,396),(991,394),(996,395),(1002,391),(1005,390),
           (1011,395),(1016,397),(1025,395),(1033,394),(1041,390),(1045,386),
           (1047,380),(1050,374),(1052,369)]
# Light construction line for the immediate support, no rendering or shadows.
support=[(887,378),(908,389),(943,395),(970,399),(1002,402),(1034,402),(1056,391)]

def draw_curves(im,pointsets,palette):
    d=ImageDraw.Draw(im)
    for points,col,width in pointsets:
        assert len(points)%3==1
        curve=[]
        for i in range(0,len(points)-1,3):
            p=points[i:i+4]
            for j in range(31):
                t=j/30; a=1-t
                ab=(a*a*a,3*a*a*t,3*a*t*t,t*t*t)
                x,y=[sum(v*q[k] for v,q in zip(ab,p)) for k in (0,1)]
                curve.append(((x-CROP[0])*S,(y-CROP[1])*S))
        for j,(a,b) in enumerate(zip(curve,curve[1:])):
            u=j/(len(curve)-1)
            w=max(1,round(width*S*min(1,.44+min(u,1-u)*7)))
            d.line([a,b],fill=palette[col],width=w)

paths=[(support,'S',.55),(footprint,'C',.83)]
for toe in digits:
    paths.extend([(toe['edge'][:-3] if toe is not digits[0] else toe['edge'][:4],'C',.83),(toe['nail'],'U',.62)])
    paths.extend((f,'P',.48) for f in toe['folds'])
assert len(digits)==5 and all(len(t['nail'])>4 and t['folds'] for t in digits)
ref=Image.open(argv[1]).convert('RGB').resize((1320,646),Image.Resampling.LANCZOS)
with ZipFile(argv[2]) as z:
    master=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
assert master.size==ref.size
zoom=lambda im: im.crop(CROP).resize((W,H),Image.Resampling.LANCZOS)
sketch=Image.new('RGB',(W,H),'#f2ece4')
draw_curves(sketch,paths,dict(S='#b0a599',C='#48382e',U='#675046',P='#8a6d60'))
overlay=Image.new('RGBA',(W,H))
draw_curves(overlay,paths,dict(S=(255,236,140,130),C=(178,40,41,194),U=(34,97,163,195),P=(31,104,75,182)))
superposed=Image.alpha_composite(zoom(ref).convert('RGBA'),overlay).convert('RGB')
tiles=[('1  ORIGINAL',zoom(ref)),('2  MONTAJE ANTERIOR',zoom(master)),('3  BOCETO LINEAL NUEVO · LOS CINCO DEDOS',sketch),('4  COTEJO INTERNO · ROJO: CONTORNO / AZUL: UÑA / VERDE: PLIEGUE',superposed)]
tile_h=H//2;tile_w=W//2
panel=Image.new('RGB',(tile_w*2+30,(tile_h+38)*2+20),'#eae2d6')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(title,im) in enumerate(tiles):
    x=10+i%2*(tile_w+10); y=8+i//2*(tile_h+38)
    ImageDraw.Draw(panel).text((x,y),title,font=f,fill='#433627')
    panel.paste(im.resize((tile_w,tile_h),Image.Resampling.LANCZOS),(x,y+25))
panel.save('PIE_BOCETO_CINCO_DEDOS_COMPARATIVA.jpg',quality=92,optimize=True)
