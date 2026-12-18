"""Diagnostic only: sample the heel contact band, preserving signed offset."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates,gaussian_filter
from lote_planos_1015 import registered,lum

XS=np.array([1234,1240,1246,1252,1258,1264,1270,1276,1282])
# Anchor line at the lower heel exit, not the upper sole edge.
EXIT=np.array([364,365,364,363,362,360,358,354,351])
OFF=np.arange(-12,15)

def main():
    a,b,c=sys.argv[1:]
    images=[registered(a),*[np.asarray(Image.open(x).convert('RGB'),float) for x in (b,c)]]
    yy=PchipInterpolator(XS,EXIT)
    w=csv.writer(sys.stdout);w.writerow(['x','anchor_y','normal_offset','original','992','1023','study_delta'])
    for k in XS:
        m=yy(k,1)
        n=np.array([-m,1])/np.hypot(m,1)
        t=np.array([1,m])/np.hypot(m,1)
        coords=np.array([k,yy(k)])[None,:,None]+n[None,:,None]*OFF[None,None,:]+t[None,:,None]*np.arange(-1,2)[:,None,None]
        values=[np.median(map_coordinates(gaussian_filter(lum(im),.65),(coords[:,1]-175,coords[:,0]-876),order=1),axis=0) for im in images]
        for q,r,o,s in zip(OFF,*values):w.writerow([k,round(float(yy(k)),1),q,*[round(float(z),1) for z in (r,o,s,s-o)]])
if __name__=='__main__':main()
