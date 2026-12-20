"""Read-only separation of luminance and opponent channel landmarks."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

REGIONS = {"A4":(range(336,352),1109,1124,1), "C4":(range(184,202),1255,1267,-1)}

def run(original, retained, candidate, out):
    frames=[registered(original)]
    frames += [np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,candidate)]
    assert all(im.shape==(259,434,3) for im in frames)
    for channel in (1,2):
        assert np.array_equal(frames[1][:,:,0]-frames[1][:,:,channel],frames[2][:,:,0]-frames[2][:,:,channel])
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","y","sigma","frame","signal","x","gradient","luminance_x","distance_from_luminance"))
        for k,(rows,lo,hi,sign) in REGIONS.items():
            for y in rows:
                for name,rgb in zip(("ref","992","1038"),frames):
                    channels=np.stack((lum(rgb),rgb[:,:,0]-rgb[:,:,2],rgb[:,:,0]-rgb[:,:,1]),axis=2)
                    v=np.median(channels[y-176:y-173,lo-880:hi-872],axis=0)
                    for sigma in (.8,1.4):
                        g=np.diff(gaussian_filter1d(v,sigma,axis=0),axis=0)[4:hi-lo+4]
                        peak=int(np.argmax(sign*g[:,0]))
                        for i,c in enumerate(("Y","R-B","R-G")):
                            p=int(np.argmax(abs(g[:,i]))) if i else peak
                            writer.writerow((k,y,sigma,name,c,lo+p+.5,round(g[p,i],3),lo+peak+.5,abs(p-peak)))

if __name__=="__main__":
    run(*sys.argv[1:])
