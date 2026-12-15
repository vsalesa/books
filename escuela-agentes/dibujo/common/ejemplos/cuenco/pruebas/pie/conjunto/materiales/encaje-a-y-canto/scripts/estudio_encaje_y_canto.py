"""Rebuild two geometrically independent junctions on a study raster."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates

ORIGIN=(876,175)
CROP_A=(124,177,242,231)
CROP_B=(232,175,303,240)
FOOT=(0,0,434,259)
OLD_A=[(1050,380),(1058,379),(1070,380),(1085,377),(1098,374),(1107,370),(1112,367)]
NEW_A=[(1050,380),(1056,391),(1064,391),(1077,389),(1089,385),(1101,381),(1108,377),(1112,369)]
OLD_LIP=[(1113,376),(1123,374),(1136,371),(1148,367),(1160,365),(1173,362)]
NEW_LIP=[(1113,376),(1123,383),(1136,383),(1148,381),(1160,376),(1173,365)]
LIP_RESTRAINED=[(1113,376),(1123,378.5),(1136,376.5),(1148,374),(1160,371),(1173,363)]
LOWER_EDGE=[(1113,390),(1123,389),(1136,387),(1148,385),(1160,382),(1173,377)]

def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def curve(points,x):
    xx,yy=np.asarray(points).T
    return PchipInterpolator(xx,yy)(np.clip(x,xx[0],xx[-1]))

def sampling(a,x,y):
    return np.stack([map_coordinates(a[...,k],[y-ORIGIN[1],x-ORIGIN[0]],order=1,mode='nearest') for k in range(3)],-1)

def u8(a):
    return np.uint8(np.clip(a+.5,0,255))

def strap(a,x,y,turn=False):
    lo,hi=curve(OLD_A,x),curve(NEW_A,x)
    domain=smooth((x-1047)/7)*smooth((1113-x)/5)*smooth((y-356)/10)
    if turn:
        # A compact tongue curves left toward its seat instead of ending in a square.
        lo_turn=1057.2+1.6*np.exp(-((y-380)/5.5)**2)-3.4*smooth((y-384)/7)
        gate=1-smooth((1075-x)/12)*(1-smooth((x-lo_turn)/2.6))
        hi=hi-2.0*np.exp(-((x-1068)/11)**2)+1.4*np.exp(-((x-1059)/5)**2)
    else: gate=1.0
    take=gate*domain*smooth((hi+.4-y)/1.8)*smooth((y-lo+6)/7)
    size=hi-lo
    v=sampling(a,x,np.minimum(y-size*smooth((y-lo+9)/10),lo-2.8))
    # Make the newly exposed turn a plane, not an outline.
    face=np.exp(-((y-hi+2.7)/5.5)**2)
    v-=(face*(16+5*np.exp(-((x-1064)/9)**2)))[...,None]
    return a*(1-take[...,None])+v*take[...,None],take

def lip(a,x,y,contained=False):
    lo,hi=curve(OLD_LIP,x),curve(NEW_LIP,x)
    domain=smooth((x-1113)/9)*smooth((1174-x)/13)
    # Anchor the top and the lower silhouette, moving only their internal break.
    band=smooth((y-lo+10)/9)*smooth((hi+13-y)/11)
    if contained:
        hi=curve(LIP_RESTRAINED,x)
        lower=curve(LOWER_EDGE,x)
        band=smooth((y-lo+10)/9)*smooth((lower-y)/np.maximum(lower-hi,3.8))
    q=y-(hi-lo)*band
    receiving=sampling(a,x,q)
    take=domain*band
    return a*(1-take[...,None])+receiving*take[...,None],take

def contact(a,x,y,leather):
    # The exposed wedge beside F1 receives its own short shadow.
    axis=1049.0+0.23*(y-386)
    wedge=np.exp(-((x-axis)/7.5)**2-((y-385.7)/4.3)**2)
    local=smooth((x-1037)/4)*smooth((1063-x)/5)*smooth((y-375)/3)*smooth((395-y)/4)
    m=wedge*local*(1-leather)
    return a-58*m[...,None],m

def panel(pics,labels,box,scale,ncols):
    w,h=(box[2]-box[0])*scale,(box[3]-box[1])*scale
    p=Image.new('RGB',(ncols*w,((len(pics)+ncols-1)//ncols)*(h+21)),'#f8f2eb')
    for i,(pic,title) in enumerate(zip(pics,labels)):
        left,top=(i%ncols)*w,(i//ncols)*(h+21)
        ImageDraw.Draw(p).text((left+7,top+5),title,fill='#38291f')
        p.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(left,top+21))
    return p

def main():
    before,reference,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB');a=np.asarray(b,float)
    yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+ORIGIN[0],yy+ORIGIN[1]
    aa,ma=strap(a,x,y);ab,mb=lip(a,x,y)
    assert not np.any((ma>0)&(mb>0))
    trial=u8(aa+ab-a)
    ta,mta=strap(a,x,y,True);tb,mtb=lip(a,x,y,True)
    assert not np.any((mta>0)&(mtb>0))
    restrained=u8(ta+tb-a)
    shadow,sm=contact(ta+tb-a,x,y,mta)
    c=u8(shadow); aa=u8(aa);ab=u8(ab);a=u8(a)
    for work,m in [(aa,ma),(ab,mb),(trial,ma+mb),(restrained,mta+mtb),(c,mta+mtb+sm)]: assert np.array_equal(work[m==0],a[m==0])
    raw=np.asarray(Image.open(reference).convert('RGB'))
    reference=Image.fromarray(np.stack([map_coordinates(raw[...,k],[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy],order=1) for k in range(3)],-1))
    ia,ib,ic=map(Image.fromarray,(aa,ab,c))
    distance=np.max(abs(c.astype(float)-a),axis=-1);red=c.copy();r=distance>=6
    red[r]=u8(red[r]*.30+np.array([251,32,28])*.70)
    ir=Image.fromarray(red)
    key='PIE_ENCAJE_A_Y_CANTO'
    ic.save(out/f'{key}_ESTUDIO.png')
    for box,label in [(CROP_A,'A_F1'),(CROP_B,'CANTO')]:
        panel([reference,b,ic,ir,Image.blend(reference,b,.5),Image.blend(reference,ic,.5)],['Original','968','973','Red vs 968','Original / 968 (50%)','Original / 973 (50%)'],box,4,3).save(out/f'{key}_{label}.jpg',quality=96)
    panel([reference,b,ia,ib,Image.fromarray(trial),Image.fromarray(restrained),ic,Image.blend(reference,b,.5),Image.blend(reference,ic,.5)],['Original','968','969: A-F1','970: footbed lip','971: first combination','972: restrained combination','973: with local contact','Original / 968 (50%)','Original / 973 (50%)'],FOOT,1,3).save(out/f'{key}_PIE.jpg',quality=94)
    for name,p,m in [('A',aa,ma),('lip',ab,mb),('strap 972',u8(ta),mta),('lip 972',u8(tb),mtb),('combined',c,mta+mtb)]:
        diff=np.max(abs(p.astype(float)-(restrained if name=='contact' else a)),axis=-1)
        print(name,int((diff>0).sum()),int((diff>=6).sum()),int((m>0).sum()))
    for px,py in [(1048,385),(1058,385),(1073,386),(1093,383),(1124,380),(1136,378),(1150,375)]:
        sel=(abs(x-px)<=2)&(abs(y-py)<=2)
        print(px,py,[round(float(np.median(v[sel]@np.array([.213,.715,.072]))),1) for v in [a,np.asarray(reference),c]])

if __name__=='__main__': main()
