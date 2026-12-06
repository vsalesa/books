"""Planos de apoyo antes de las uñas. Uso: python prueba_encaje_dedos.py original.png."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter,distance_transform_edt,map_coordinates
from mapa_apoyos_dedos import F,BOX,REF_BOX,spline
from io import BytesIO
from zipfile import ZipFile

ROI=(886,326,1040,402)
def smooth(v):
    a=np.clip(v,0,1);return a*a*(3-2*a)
def render(im,contact=True):
    full=np.asarray(im).astype(float);x0,y0,x1,y1=ROI
    Y,X=np.mgrid[y0:y1,x0:x1]; wh=X.shape[::-1]
    core=full[y0:y1,x0:x1,:]
    old=np.interp(X,[890,909,925,948,978,1008,1024,1034],[355,355,369,382,392,397,393,386])
    # Obtain the actual receiving leather by sampling below the displaced old contour.
    ry=old+3.1+np.minimum(np.maximum(0,(Y-old)/4),2.1)
    leather=np.stack([map_coordinates(full[:,:,i], [ry,X],order=1) for i in range(3)],axis=-1)
    leather=gaussian_filter(leather,(1.4,2.4,0))
    gate=smooth((X-x0)/12)*smooth((x1-X)/7)*smooth((y1-Y)/4)
    replace=gate*smooth((Y-old+16)/10)*smooth((old+9-Y)/4)
    result=core+replace[...,None]*(leather-core)
    toes=[]
    for i,coords,anchor in F:
        dx=0.; dy={5:1.6,4:2.5,3:1.8,2:1.3,1:4.7}[i]
        end=max(y for _,y in coords)
        pts=[(x+dx,y-dy*max(0,(y-end+20)/20)**2) for x,y in coords]
        top=np.asarray(pts[0]); foot=np.asarray((anchor[0]+dx,anchor[1]-dy))
        ux,uy=(foot-top)/np.linalg.norm(foot-top)
        along=(X-foot[0])*ux+(Y-foot[1])*uy
        across=(X-foot[0])*(-uy)+(Y-foot[1])*ux
        outline=spline(pts)
        imask=Image.new('L',(wh[0]*3,wh[1]*3))
        ImageDraw.Draw(imask).polygon([((x-x0)*3,(y-y0)*3) for x,y in outline], fill=255)
        alpha=np.asarray(imask.resize(wh,Image.Resampling.LANCZOS)).astype(float)/255
        distal=gate*smooth((Y-old+24)/15)
        depth=distance_transform_edt(alpha>.5)
        luma=(201+9*np.exp(-((along+11)/11)**2-((across+2)/11)**2)
              -17*np.exp(-((along-1.6)/5.5)**2)
              -12*np.exp(-((across-({5:5,4:8,3:10,2:12,1:15}[i]))/5.5)**2))
        fine=core[...,1]-gaussian_filter(core[...,1],2.2)
        luma+=np.clip(fine*.15,-2.8,2.8)
        luma-=4*np.exp(-depth/2.)
        if contact:
            # Give each digit a curved plane: preserve light at the top, rotate on its lower outer rim.
            vol=np.exp(-((along+.5)/6.7)**2)*smooth((4.5-depth)/4.5)
            cleft=np.exp(-((across-(6.0 if i<=2 else 4.5))/4.5)**2)*np.exp(-((along+6.5)/9)**2)
            luma+=7*np.exp(-((across+2)/8.5)**2-((along+10)/8.)**2)
            luma-=(8.8 if i<=2 else 6.5)*vol+8.1*cleft
        tones=luma[...,None]+[5.2,-.4,-7.]
        toes.append((i,alpha,distal,tones,foot,across))
    if contact:
        # Shadow under, not an outline over, the five different shapes.
        for i,alpha,distal,tones,foot,across in toes:
            r=gaussian_filter(alpha,1.9)
            shift=map_coordinates(r,[Y-y0-(1.4 if i<4 else .9),X-x0-(.45 if i<3 else .2)],order=1,mode='nearest')
            shadow=np.maximum(0,shift-alpha)*smooth((Y-foot[1]+4)/6)*gate
            result-=shadow[...,None]*(17 if i in (1,2) else 12)
    for i,a,d,t,_,_ in toes:
        effective=a*d
        result+=effective[...,None]*(t-result)
    out=np.asarray(im).copy()
    out[y0:y1,x0:x1]=np.rint(np.clip(core+gate[...,None]*(result-core),0,255)).astype('uint8')
    ch=np.any(out!=np.asarray(im),axis=2); y,x=np.where(ch)
    assert int(x.min())>=x0 and int(y.min())>=y0 and int(x.max())<x1 and int(y.max())<y1
    print(contact,int(ch.sum()),[int(x.min()),int(y.min()),int(x.max()),int(y.max())])
    return Image.fromarray(out)
def main(ref):
    orig=Image.open(ref).convert('RGB')
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:base=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
    items=[orig,base,render(base,False),render(base,True)]
    sheet=Image.new('RGB',(1584,415),'#e7ded2');d=ImageDraw.Draw(sheet)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for n,(label,im) in enumerate(zip(['Original','Antes','A · Apoyos reconstruidos','B · Apoyo y giro por dedo'],items)):
        x=n*396+6;d.text((x,8),label,font=f,fill='#30251f')
        q=im.copy();q.thumbnail((382,190));sheet.paste(q,(x,32))
        q=im.crop(REF_BOX if not n else BOX);q=q.resize((382,round(382*q.height/q.width)),Image.Resampling.LANCZOS)
        sheet.paste(q,(x,228))
    sheet.save('DEDOS_ENCAJE_CUERO_COMPARATIVA.jpg',quality=92,optimize=True)
if __name__=='__main__':main(sys.argv[1])
