"""Use pie-correas staging; pass three image inputs, then the 581–583 script path."""
from pathlib import Path
import sys
prior=Path(sys.argv.pop(4))
g={'__file__':str(prior.resolve()),'__name__':'__main__'}
exec(prior.read_text().split('\nbase=Image.fromarray(B)')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
src=Image.fromarray(B)
prev=np.uint8(np.clip(np.rint(B.astype(float)+(leather+thread)[...,None]),0,255))
# Protect the two edges where the thread was painted, and the sole and skin.
mask=(Y>=305)&(Y<=389)&(u>.15)&(u<.855)&(h>6.5)
assert not ((mask&inner)|(mask&outer)).any()
w=mask*smooth((Y-305)/13)*smooth((389-Y)/6)*smooth((u-.15)/.102)*smooth((.855-u)/.12)*smooth((h-6.5)/6)
# Value maps across the curve, painted as a handful of linked broad planes.
def field(dark,light,offset,spread,late):
    turn=.56+offset-.12*smooth((Y-335)/46)
    no_edge=smooth((u-turn+.07)/.27)
    deep=no_edge*(.76+.24*smooth((Y-338)/37))
    mid=.35+offset-.07*smooth((Y-327)/49)
    lit=np.exp(-.5*((u-mid)/spread)**2)*(.73+.27*np.exp(-.5*((Y-346)/17)**2))
    down=smooth((Y-365)/20)*smooth((14-h)/8)
    return w*(light*lit-dark*deep-late*down+0.9*grain)
A=[('Original',near_ref),('452',src),('583',Image.fromarray(prev))]
rows=[]
for n,params in [(584,(46,36,-.015,.23,13)),(585,(38,40,.095,.25,17)),(586,(33,29,-.06,.22,29))]:
    v=field(*params)
    f=np.uint8(np.clip(np.rint(B.astype(float)+(v+thread)[...,None]),0,255))
    diff=np.any(f!=prev,axis=-1)
    assert diff.any() and np.array_equal(f[~(face|mask)],prev[~(face|mask)])
    assert np.array_equal(f[inner|outer],prev[inner|outer])
    print(n,int(diff.sum()),float(np.mean(np.abs(f[diff].astype(float)-prev[diff]))))
    A.append((str(n),Image.fromarray(f)))
    rows.append((str(n),Image.composite(Image.new('RGB',src.size,'#d32130'),Image.fromarray(prev),Image.fromarray(np.uint8(diff)*255)),int(diff.sum())))
crop=(1024,303,1130,410)
foot=(876,175,1310,434)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
sheet=Image.new('RGB',(1260,846),'#f4ede3')
d=ImageDraw.Draw(sheet)
for i,(label,m) in enumerate(A):
 x,y=i%3*420+10,i//3*423+5
 d.text((x+10,y),label,font=font,fill='#38291f')
 for j,z in enumerate([m,Image.blend(near_ref,m,.5)]):
  sheet.paste(z.crop(crop).resize((151,152)),(x+10+j*168,y+27))
 d.text((x+180,y+184),'50 %',font=font,fill='#38291f')
 whole=aligned if i==0 else m
 sheet.paste(whole.crop(foot).resize((344,205)),(x+10,y+207))
sheet.save('PIE_CORREA_A_MASAS_TONALES_COTEJO.jpg',quality=91,optimize=True)
red=Image.new('RGB',(1260,408),'#f4ede3')
rd=ImageDraw.Draw(red)
for j,(n,m,count) in enumerate(rows):
 x=10+420*j
 rd.text((x+10,9),f'{n} vs 583 · {count} px',font=font,fill='#38291f')
 red.paste(m.crop(crop).resize((151,152),Image.Resampling.NEAREST),(x+10,36))
 red.paste(m.crop(foot).resize((344,205),Image.Resampling.NEAREST),(x+10,195))
red.save('PIE_CORREA_A_MASAS_TONALES_CAMBIOS.png',optimize=True)
