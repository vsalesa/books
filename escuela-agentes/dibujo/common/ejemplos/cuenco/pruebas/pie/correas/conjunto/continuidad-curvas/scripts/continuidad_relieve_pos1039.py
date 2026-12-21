"""Audit rendered relief against reference in active areas and unedited collars."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

# Windows expressed as x0,y0,x1,y1 in the retained foot framing;
# sample three bands: in-footprint, adjacent normal and along-tangent seam.
Z={
    "A2": (1,(1102,301,1109,307),(1098,301,1102,307),(1102,307,1109,311)),
    "A5": (1,(1131,366,1141,373),(1143,366,1146,373),(1131,373,1141,376)),
    "B4": (0,(1207,351,1216,356),(1207,357,1216,361),(1216,351,1220,356)),
    "C3": (1,(1248,211,1254,218),(1254,211,1258,218),(1248,218,1254,222)),
    "D1": (1,(1267,243,1277,250),(1278,243,1282,250),(1267,250,1277,254)),
}

def run(original,retained,trial,out):
    inputs=[registered(original),*(np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,trial))]
    ims=list(map(lum,inputs))
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","area","normal_rms_992","normal_rms_1039","longitudinal_rms_992","longitudinal_rms_1039"))
        for k,(axis,*windows) in Z.items():
            for s in (.55,1.15,1.85):
                vv=[gaussian_filter(v,s) for v in ims]
                dn=[np.diff(v,axis=axis) for v in vv]
                dt=[np.diff(v,axis=1-axis) for v in vv]
                for label,(x0,y0,x1,y1) in zip(("working","normal_neighbor","along_exit"),windows):
                    sl=np.s_[y0-175:y1-175,x0-876:x1-876]
                    vals=[np.sqrt(np.mean(((v-q[0])[sl])**2)) for q in (dn,dt) for v in q[1:]]
                    w.writerow((k,s,label,*np.round(vals,4)))
if __name__=="__main__":
    run(*sys.argv[1:])
