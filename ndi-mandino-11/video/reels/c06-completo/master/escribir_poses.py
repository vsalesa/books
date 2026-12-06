import json
from pathlib import Path
w=Path(__file__).resolve().parent
d={}
for line in (w/'poses_base.tsv').read_text().splitlines():
 k,v=line.split('\t'); d[k]=[]
 for item in v.split(';') if v else []:
  *p,cl=item.split(','); d[k].append([*(float(x) for x in p),cl])
(w/'poses.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
