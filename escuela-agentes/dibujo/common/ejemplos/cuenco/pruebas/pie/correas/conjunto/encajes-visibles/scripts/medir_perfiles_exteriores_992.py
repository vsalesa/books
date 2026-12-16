"""Usage: python medir_perfiles_exteriores_992.py ORIGINAL.png ENCAJES_992_ESTUDIO.png output
C4/D2 diagnostic only. Sample horizontal scanlines, report position not width.
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter1d
from scipy.signal import find_peaks

GROUPS = {
    'C4': (range(188, 214, 2), 1266, 1293, (1248, 177, 1300, 224)),
    'D2': (range(274, 316, 3), 1274, 1309, (1245, 264, 1310, 321)),
}

def edge(row):
    peaks = []
    for sigma in (0.8, 1.4):
        gradient = np.gradient(gaussian_filter1d(row, sigma))
        candidates = sorted(find_peaks(gradient)[0], key=lambda i: gradient[i], reverse=True)
        if not candidates or gradient[candidates[0]] < 7:
            return None, 'weak'
        p = candidates[0]
        if len(candidates)>1 and gradient[candidates[1]] >= 0.72*gradient[p]:
            return None, 'competing'
        if not 3 <= p < len(row)-4:
            return None, 'boundary'
        if np.median(row[p+2:p+5]) < 185 or np.median(row[p-3:p]) > 183:
            return None, 'not dark edge against light'
        peaks.append(p)
    if abs(peaks[0]-peaks[1]) > 1:
        return None, 'unstable at two scales'
    return float(np.mean(peaks)), 'candidate'

def main(original, study, destination):
    dest = Path(destination)
    dest.mkdir(parents=True, exist_ok=True)
    b = Image.open(study).convert('RGB')
    if b.size != (434,259):
        raise ValueError('Expected registered study crop')
    raw = np.asarray(Image.open(original).convert('RGB'))
    y,x = np.indices((259,434), dtype=float)
    xy = (237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o = Image.fromarray(np.stack([map_coordinates(raw[...,k], xy, order=1) for k in range(3)],-1))
    layers = (o,b,Image.blend(o,b,.5))
    grays = [np.asarray(i.convert('L'),dtype=float) for i in layers[:2]]
    panel = Image.new('RGB',(688,542),'#f4f0e9')
    dr = ImageDraw.Draw(panel)
    font = ImageFont.truetype('DejaVuSans.ttf',14)
    dr.text((8,6),'Clean images | cyan / yellow: candidate edges; not widths',font=font,fill='#232323')
    with (dest/'perfiles_exteriores_992.csv').open('w',newline='') as fh:
        writer=csv.writer(fh)
        writer.writerow(['id','y','original_x','study_x','study_minus_original_px','original_status','study_status'])
        for index,(name,(stations,left,right,box)) in enumerate(GROUPS.items()):
            l,t,r,bottom=box
            panels=[i.crop((l-876,t-175,r-876,bottom-175)).resize(((r-l)*3,(bottom-t)*3),Image.Resampling.NEAREST) for i in layers]
            for y0 in stations:
                measurements=[edge(im[y0-175,left-876:right-876]) for im in grays]
                points=[None if p is None else left+p for p,_ in measurements]
                both=all(p is not None for p in points)
                writer.writerow([name,y0,*points,points[1]-points[0] if both else None,*(s for _,s in measurements)])
                if both:
                    for j,col in enumerate(('cyan','yellow')):
                        x0=(points[j]-l)*3; yy=(y0-t)*3
                        for z in (j,2):
                            ImageDraw.Draw(panels[z]).ellipse((x0-2,yy-2,x0+2,yy+2),outline=col,width=1)
            for j,(im,header) in enumerate(zip(panels,('Original','992','Original / 992 50%'))):
                xx=8+j*226; yy=31+index*235
                dr.text((xx,yy),name+' · '+header,font=font,fill='#232323')
                panel.paste(im,(xx,yy+22))
    panel.save(dest/'PERFILES_EXTERIORES_992.jpg',quality=84)

if __name__=='__main__':
    main(*sys.argv[1:])
