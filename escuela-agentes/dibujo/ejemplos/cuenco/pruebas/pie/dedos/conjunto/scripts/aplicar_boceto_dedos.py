"""Reproduce the shape-only study on a copy of the montage.
Usage: python aplicar_boceto_dedos.py original.png CUENCO_MONTAJE_SEPIA.ora [capa_anterior.png]
The reference is only used for the final comparison panels, never for paint.
"""
import ast
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter

here=Path(__file__).parent
tree=ast.parse((here/'boceto_cinco_dedos.py').read_text())
digits=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
            and any(isinstance(t,ast.Name) and t.id=='digits' for t in n.targets))
with ZipFile(sys.argv[2]) as z:
    master=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
box=(886,314,1050,406)
x0,y0,x1,y1=box
w,h=x1-x0,y1-y0
S=6

def cubic(points):
    out=[]
    for i in range(0,len(points)-1,3):
        p=np.array(points[i:i+4])
        t=np.linspace(0,1,65)
        out.extend(np.column_stack(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3))@p)
    return out

# Use the exact same visible footprint as the sketch, not a second wider contour.
sole_edge=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
               and any(isinstance(t,ast.Name) and t.id=='footprint' for t in n.targets))
def geometry(name):
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))
def at(p):
    return ((p[0]-x0)*S,(p[1]-y0)*S)
mask=Image.new('L',(w*S,h*S))
ImageDraw.Draw(mask).polygon([at(p) for p in [(891,307),(1057,307),(1057,369)]+list(reversed(cubic(sole_edge)))+[(889,334)]],fill=255)
mask=np.asarray(mask.resize((w,h),Image.Resampling.LANCZOS)).astype(float)/255
y,x=np.mgrid[y0:y1,x0:x1].astype(float)
orig=np.asarray(master).astype(float)
roi=orig[y0:y1,x0:x1]
def smoothstep(t):
    t=np.clip(t,0,1); return t*t*(3-2*t)
def gauss(a,b,rx,ry):
    return np.exp(-.5*((x-a)/rx)**2-.5*((y-b)/ry)**2)

# Approximate sepia base from the existing skin/insole; no new light or cast shadows.
# Lift useful high-frequency variation only from the master, suppress old drawn
# digit contours and white blocks. The mark mask below puts them back independently.
high=np.clip(roi-gaussian_filter(roi,(1.2,1.2,0)),-2.8,2.8)
skin=np.zeros_like(roi)+[181,174,168]
for a,b,rx,ry,gain in [(917,343,34,16,19),(970,347,33,26,17),(1022,349,38,25,11)]:
    skin+=gain*gauss(a,b,rx,ry)[:,:,None]
skin+=high*.55
insole=np.zeros_like(roi)+[130,123,117]
insole+=(11*gauss(909,372,31,16)+7*gauss(1036,378,21,15))[:,:,None]+high*.5

# Smooth seam into unedited instep; the old pad and white halos are removed only here.
extent=(smoothstep((x-889)/10)*smoothstep((1050-x)/15)
       *smoothstep((y-(328+.20*(x-900)))/15)*smoothstep((404-y)/5))
# Protect the old top edge where the first toe grazes the sole.
extent*=smoothstep((y-(338-.24*(x-900)))/5)
# Protect the sole stitch at independently inspected support anchors.
stitch_y=np.interp(x,[886,900,930,970,1000,1030,1049],[373,388,400,407,406,400,395])
extent*=smoothstep((stitch_y-1.5-y)/4.5)
stroke=Image.new('RGBA',(w*S,h*S))
draw=ImageDraw.Draw(stroke)
def mark(points,color,px,fade_start=True,fade_end=True,axis=False):
    path=cubic(points)
    for i,(a,b) in enumerate(zip(path,path[1:])):
        t=i/(len(path)-1)
        taper=min(1.,.22+(t if fade_start else .2)*7,.4+((1-t) if fade_end else .2)*7)
        pressure=(.50+.50*min(1.0,abs(t-.27)*3.1)) if axis else 1.0
        draw.line([at(a),at(b)],fill=(*color[:3],round(color[3]*taper*pressure)),
                  width=max(1,round(px*S*taper)))
for j,toe in enumerate(digits):
    edge=toe['edge']
    # Preserve the shape that came from the sketch. Start under the group root.
    if j in (1,2,3,4):
        mark(edge if j in (3,4) else edge[:-3],(94,82,73,[0,117,112,119,107][j]),[0,1.10,1.18,1.16,1.06][j],axis=True)
    mark(toe['nail'],(106,94,83,178 if j==0 else 132),1.15 if j==0 else 1.02)
    if 'nail_hint' in toe:
        mark(toe['nail_hint'],(108,96,86,75),.7)
    if j==0:
        mark(geometry('large_nail_upper'),(112,96,83,129),.95)
    for f in toe['folds']:
        mark(f,(112,100,90,125),.96)
m=np.asarray(stroke.resize((w,h),Image.Resampling.LANCZOS)).astype(float)

alpha=extent[:,:,None]
# Separations in the sketch reach past the color replacement; do not make
# the opacity ramp falsely read as the visible length of a toe.
# Existing leather is protected: only pixels in the independently observed
# upper skin region receive a faint continuation of the line.
base=roi*(1-alpha)+(mask[:,:,None]*skin+(1-mask[:,:,None])*insole)*alpha
upper_skin=smoothstep((roi.mean(axis=2)-151)/39) * smoothstep((x-908)/14)*smoothstep((1049-x)/9)
sup=np.maximum(extent,.64*upper_skin)
# One pale flat value shows the nail plane while the hidden side stays unlined.
# This is a material swatch on the sketch, not a pass of shadows or gradients.
plate=Image.new('L',(w*S,h*S))
ImageDraw.Draw(plate).polygon([at(p) for p in geometry('large_nail_plane')],fill=255)
plate_alpha=np.asarray(plate.resize((w,h),Image.Resampling.LANCZOS)).astype(float)/255*mask*sup
base+=plate_alpha[:,:,None]*[34.0,31.0,27.0]
line_strength=(m[:,:,3]/255*mask*sup)[:,:,None]
flattened=np.rint(np.clip(base*(1-line_strength)+m[:,:,:3]*line_strength,0,255)).astype('uint8')
out=np.asarray(master).copy()
out[y0:y1,x0:x1]=flattened
changed=np.any(out!=np.asarray(master),axis=2)
assert changed.sum()>1000 and changed.sum()==changed[y0:y1,x0:x1].sum()
assert (out[y0:y1,x0:x1][sup==0]==roi[sup==0]).all()
candidate=Image.fromarray(out)
candidate.save('CANDIDATO_COMPLETO_LOCAL.png')
# Store an exactly reproducible, economical patch for the editable project.
# For exact reconstruction, place it at box origin with Normal, 100% opacity.
rgba=np.dstack((flattened,np.where(changed[y0:y1,x0:x1],255,0).astype('uint8')))
patch=Image.fromarray(rgba,'RGBA')
patch.save('PIE_DEDOS_CORRECCION_CAPA.png',optimize=True)
check=master.copy();check.paste(patch,(x0,y0),patch)
assert np.array_equal(np.asarray(check),out)
print(f'{changed.sum()} pixels modified; reproduction by overlay verified')

ref=Image.open(sys.argv[1]).convert('RGB').resize(master.size,Image.Resampling.LANCZOS)
crop=(883,303,1078,430)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def render(ims,labels,tile):
    cols=len(ims);ww=tile*cols;hh=round(ww*0.68)+50
    c=Image.new('RGB',(ww,hh),'#f4ede3')
    d=ImageDraw.Draw(c)
    for i,(im,lab) in enumerate(zip(ims,labels)):
        left=i*tile
        d.text((left+6,10),lab,font=font,fill='#473728')
        h1=round(tile*(crop[3]-crop[1])/(crop[2]-crop[0]))
        h2=round(tile*im.height/im.width)
        c.paste(im.crop(crop).resize((tile-2,h1),Image.Resampling.LANCZOS),(left+1,36))
        c.paste(im.resize((tile-2,h2),Image.Resampling.LANCZOS),(left+1,46+h1))
    return c.crop((0,0,ww,52+h1+h2))
before=master.copy()
if len(sys.argv)>3:
    prior=Image.open(sys.argv[3]).convert('RGBA')
    assert prior.size==(w,h)
    before.paste(prior,(x0,y0),prior)
    assert np.any(np.asarray(before)!=out)
labels=['ANTES · UÑA REDONDEADA' if len(sys.argv)>3 else 'ANTES · MONTAJE VIGENTE',
        'DESPUÉS · BORDE VISIBLE DE LA UÑA F2','REFERENCIA ORIGINAL']
render([before,candidate,ref],labels,420).save(
    'PIE_DEDOS_APLICADOS_COMPARATIVA.jpg',quality=90,optimize=True)
