"""Normal cuts for four untouched neighborhoods and the lower C4 join."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def main():
    ref=lum(registered(sys.argv[1])); base=lum(np.asarray(Image.open(sys.argv[2]).convert("RGB"),float))
    w=csv.writer(sys.stdout);w.writerow(["zone","x","y","reference","retained","ref_minus_base"])
    for zone,axis,stations,lo,hi in (
        ("A2-interior",0,[1058,1061,1064],269,282),
        ("B2-shoulder",0,[1177,1180,1183],296,312),
        ("B4-distal",0,[1206,1209,1212],336,351),
        ("D3-upper",1,[303,306,309],1262,1280),
        ("C4-lower",1,[238,241,244,247,250,253,256],1268,1292),
        ("D2-upper",1,[285,289,293,297,301],1285,1310),
        ("C1-entry",0,[1147,1150,1153,1156],198,221),
    ):
        for u in stations:
            for v in range(lo,hi):
                x,y=(u,v) if not axis else (v,u)
                a,b=(float(m[y-175,x-876]) for m in (ref,base))
                w.writerow([zone,x,y,round(a,1),round(b,1),round(a-b,1)])
if __name__=="__main__":
    main()
