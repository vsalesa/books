"""Read-only comparison of local arc positions and joins; no drawing."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def load(p):
    return lum(np.asarray(Image.open(p).convert("RGB"),float))

def edge(arr,y,lo,hi):
    d=np.diff(arr[y-175,lo-876:hi+1-876])
    n=int(np.argmax(d))
    return lo+n,float(d[n])

def main():
    ref,base,test=lum(registered(sys.argv[1])),load(sys.argv[2]),load(sys.argv[3])
    w=csv.writer(sys.stdout)
    w.writerow(["zone","x_or_strip","y","ref_peak_x","ref_ly","base_peak_x","base_ly","study_peak_x","study_ly"])
    for zone,lo,hi,ys in [
        ("C4-outer",1270,1290,range(196,225,2)),
        ("C4-wide",1255,1290,range(196,225,2)),
        ("A4-normal",1106,1121,range(326,348,2)),
    ]:
        for y in ys:
            result=[edge(z,y,lo,hi) for z in (ref,base,test)]
            w.writerow([zone,f"{lo}-{hi}",y,*[t for x,l in result for t in (x,round(l,1))]])
    # Positive / negative slope along the tangent, not an outer boundary.
    for zone,xs,ys in [
        ("A4-join",range(1111,1118,2),(329,330,331,341,342,343)),
        ("C4-join",range(1273,1284,2),(204,205,206,214,215,216,217)),
    ]:
        for y in ys:
            for x in xs:
                data=[round(float(z[y+1-175,x-876]-z[y-175,x-876]),1) for z in (ref,base,test)]
                w.writerow([zone,x,y,"",data[0],"",data[1],"",data[2]])
if __name__=="__main__":
    main()
