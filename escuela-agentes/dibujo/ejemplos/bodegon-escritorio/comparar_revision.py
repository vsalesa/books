from PIL import Image,ImageOps,ImageDraw,ImageFont
import sys
a,b,alternate=[Image.open(x).convert('RGB') for x in sys.argv[1:4]]
large=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
normal=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
w=1300
out=Image.new('RGB',(w,1023),(239,232,218))
d=ImageDraw.Draw(out)
def label(t,x,y,font=normal):d.text((x,y),t,font=font,fill='#38291f')
for i,(t,m) in enumerate([('Antes',a),('Después · pluma seleccionada',b)]):
 x=12+i*648
 label(t,x,12,large)
 sample=m.copy();sample.thumbnail((630,442))
 out.paste(sample,(x+(630-sample.width)//2,43))
for i,(tag,box) in enumerate([
 ('Paño · crestas y trama',(20,698,530,818)),
 ('Latón · pie y reflejos',(526,550,748,667)),
 ('Libro · tapa, canto y páginas',(147,541,534,711)),
 ('Cerámica · boca, tinta y esmalte',(732,578,897,699))]):
 x=16+(i%2)*648;y=495+(i//2)*183
 label(tag,x,y,large)
 for j,im in enumerate((a,b)):
  seg=im.crop(box);seg.thumbnail((310,133))
  out.paste(seg,(x+j*309+(308-seg.width)//2,y+26))
  label(('Antes','Después')[j],x+j*309,y+162)
part=(731,448,927,702)
for i,(m,txt) in enumerate([(alternate,'Sin pluma: se distingue el nivel de tinta'),(b,'Con pluma: se reconoce el uso a distancia')]):
 x=18+648*i
 seg=m.crop(part);seg.thumbnail((112,133))
 out.paste(seg,(x,884));label(txt,x+120,919)
out.save(sys.argv[4],quality=89,optimize=True)
