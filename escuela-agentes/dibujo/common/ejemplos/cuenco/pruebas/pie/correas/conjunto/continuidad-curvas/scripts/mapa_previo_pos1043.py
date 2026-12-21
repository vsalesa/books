"""Show eleven proposed supports on the unchanged reference and retained study."""
import argparse
from PIL import Image,ImageDraw
from lote_planos_1015 import registered,asim

# Boxes locate observations; they are not editable pixel masks.
ZONES={
    'A2': ((1122,306,1129,311),(1122,306,1129,311),(1118,299,1130,321)),
    'A3': ((1055,328,1076,347),(1052,328,1072,347),(1046,322,1083,353)),
    'A4': ((1112,324,1122,340),(1101,324,1122,340),(1096,318,1128,346)),
    'B3': ((1130,310,1153,324),(1130,307,1153,323),(1126,301,1157,335)),
    'B4': ((1207,345,1216,355),(1207,345,1216,355),(1204,339,1219,360)),
    'C1': ((1196,220,1207,226),(1196,220,1207,226),(1190,216,1210,235)),
    'C3': ((1248,217,1252,222),(1248,217,1252,222),(1240,210,1257,229)),
    'C4': ((1255,207,1263,213),(1256,207,1265,213),(1249,203,1273,224)),
    'D2': ((1283,259,1298,289),(1280,259,1296,289),(1274,253,1302,297)),
    'D4': ((1239,341,1249,347),(1239,341,1249,347),(1234,337,1253,354)),
    'D5': ((1260,268,1264,275),(1260,268,1264,275),(1248,261,1273,282)),
}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','retained','plate'):
        p.add_argument(n)
    a=p.parse_args()
    ims=(asim(registered(a.original)),Image.open(a.retained).convert('RGB'))
    assert all(im.size==(434,259) for im in ims)
    plate=Image.new('RGB',(890,6*250+280),'#f4ede3')
    d=ImageDraw.Draw(plate)
    for i,im in enumerate(ims):
        lx=6+i*440
        d.text((lx,4),('REF','992')[i],fill='black')
        plate.paste(im,(lx,18))
        for k,boxes in ZONES.items():
            l,t,r,b=boxes[i]
            xx=lx+l-876; yy=18+t-175
            d.rectangle((xx,yy,lx+r-876,18+b-175),outline='#e7203c',width=2)
            d.text((xx-2,yy-13),k,fill='#ffdc41',stroke_width=1,stroke_fill='#181818')
    for j,(k,boxes) in enumerate(ZONES.items()):
        l,t,r,b=boxes[2]
        gx=j%2*440+6; gy=j//2*250+282
        d.text((gx,gy),k,fill='black')
        for i,im in enumerate(ims):
            left=gx+i*220
            d.text((left+27,gy),('REF','992')[i],fill='black')
            sc=5
            plate.paste(im.crop((l-876,t-175,r-876,b-175)).resize(((r-l)*sc,(b-t)*sc),Image.Resampling.NEAREST),(left,gy+16))
            x1,y1,x2,y2=boxes[i]
            d.rectangle((left+(x1-l)*sc,gy+16+(y1-t)*sc,left+(x2-l)*sc,gy+16+(y2-t)*sc),outline='#e7203c',width=2)
    plate.save(a.plate,quality=94)
if __name__=='__main__':
    main()
