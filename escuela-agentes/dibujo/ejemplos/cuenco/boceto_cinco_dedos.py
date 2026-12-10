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
    { 'edge': [(925, 322), (916, 329), (912, 335), (907, 339), (902, 342), (898, 348), (899, 352), (899, 359), (905, 364), (915, 366)],
      'nail': [(909.6, 342.1), (913.5, 342.3), (918.5, 344.6), (920.0, 347.2), (920.7, 348.1), (921.1, 348.8), (921.4, 349.7)],
      'folds': [[(918, 334), (920, 334), (923, 336), (924, 337)]] },
    { 'edge': [(959,313),(951,318),(938,326),(931,337),(929,341),(925,347),(923,352),(920,358),(916.6,362.5),(918.3,369.6),(924,381),(935,383),(941,381)],
      'nail': [(934.7, 360.4), (935.5, 361.9), (936.4, 363.6), (935.8, 365.5), (935.3, 367.0), (934.1, 368.5), (932.5, 368.5), (929.3, 367.1), (925.0, 365.2), (922.1, 363.9), (921.1, 363.2), (921.9, 361.9), (923.0, 360.8)],
      'nail_hint': [(926.5,357.5),(928.1,357.3),(930.1,357.9),(931.6,358.7)],
      'folds': [[(929, 345), (932, 344), (936, 345), (939, 347)], [(935, 341), (936.5, 340.8), (938.7, 341.4), (940, 342.5)]] },
    { 'edge': [(989,321),(981,325),(974,330),(966,341),(962,347),(955,350),(950.6,358.3),(945.7,366.4),(941.1,374.7),(941.9,380.4),(948,389),(960,392),(973,389)],
      'nail': [(948.2, 369.6), (950.6, 366.3), (954.9, 367.2), (957.6, 369.1), (961.8, 371.2), (964.5, 374.7), (963.5, 377.3), (963.0, 378.4), (961.2, 379.8), (959.7, 380.2), (956.9, 378.9), (952.1, 377.0), (948.2, 375.3)],
      'folds': [[(955.8, 355.8), (957.7, 355.9), (960, 357.2), (962, 359.4)], [(958.2, 352.1), (959.0, 352.2), (959.6, 352.8), (960.4, 353.4)]] },
    { 'edge': [(1020,324),(1010,326),(1002,335),(993,344),(989,348),(983.8,353.3),(981.8,359.4),(979.1,366.9),(973.9,372.4),(972.9,379.1),(972.3,381.8),(971.9,385.2),(971.8,387.0)],
      'nail': [(973.9, 378.7), (975.8, 375.9), (979.3, 373.8), (982.2, 374.9), (985.0, 376.5), (989.3, 379.4), (990.4, 382.1), (990.5, 383.7), (988.3, 386.2), (985.4, 386.9), (980.6, 385.5), (977.2, 383.7), (974.4, 383.1)],
      'folds': [[(980, 363), (983, 362.9), (988, 364.6), (991, 367)], [(985, 358.5), (987.5, 358.7), (989.3, 359.8), (991, 361.4)], [(981.3, 366.7), (983, 366.6), (984.5, 367), (986.1, 368.2)]] },
    { 'edge': [(1037,338),(1035,337.8),(1029,342.5),(1025.0,348.6),(1021.7,353.9),(1018.7,361.0),(1016.1,366.9),(1013.4,373.0),(1008.2,377.7),(1006.8,383.0),(1006.2,384.3),(1005.5,386.3),(1005.2,387.8)],
      'nail': [(1009.5, 381.8), (1011.4, 378.1), (1014.3, 377.2), (1016.5, 378.2), (1018.7, 379.5), (1020.6, 381.9), (1020.0, 384.3), (1019.1, 386.1), (1016.9, 386.6), (1015.0, 385.9), (1013.4, 385.1), (1010.9, 384.2), (1009.6, 383.3)],
      'folds': [[(1018, 368), (1020.4, 367.7), (1022.7, 368.6), (1024.1, 369.8)], [(1022.4, 365.5), (1023.7, 365.4), (1024.8, 365.8), (1026.5, 366.8)]] },
]
# Visible plate of the broad toe: a flat, open-sided wedge, not a closed oval.
large_nail_upper=[(909.6,342.1),(915.4,339.7),(924.9,335.5),(930.1,337.1)]
large_nail_plane=[(910,342),(915,339),(923,336.8),(929.2,337.5),
                  (927.1,340.8),(924.7,344.6),(921.4,349.5),
                  (918.2,346.7),(913.5,343.9)]
# Shared outline for construction and the applied candidate, from left to right.
# Pads narrow obliquely as they approach the support; no uniform scaling.
footprint=[(897,338),(900,338),(904,337),(907,339),
           (902,345),(902,352),(903,357),(905,363),(912,368),(918,369.6),
           (920.8,376.5),(932.5,380.8),(941.9,380.4),
           (945.8,386.4),(956.7,389.1),(971.8,387.0),
           (975.8,391.6),(982.0,394.0),(987.7,393.2),(995.1,393.1),(1002.0,391.1),(1005.2,387.8),
           (1009.9,392.2),(1018.6,393.6),(1026.5,391.2),(1032.6,389.1),(1037.9,386.2),(1041.4,382.0),
           (1045.3,377.4),(1047.4,373.8),(1052,369)]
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

paths=[(support,'S',.55),(footprint,'C',.75),(large_nail_upper,'U',.40)]
for idx,toe in enumerate(digits):
    side=toe['edge'][:4] if idx==0 else toe['edge'] if idx in (3,4) else toe['edge'][:-3]
    paths.extend([(side,'C',.83),(toe['nail'],'U',.62)])
    paths.extend((f,'P',.48) for f in toe['folds'])
    if 'nail_hint' in toe: paths.append((toe['nail_hint'],'P',.36))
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
