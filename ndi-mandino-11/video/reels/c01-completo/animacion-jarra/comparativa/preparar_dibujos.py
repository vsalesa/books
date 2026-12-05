from pathlib import Path
src=Path(__file__).resolve().parents[1]/'animar.py'
ns={'__file__':str(src)}
exec(compile(src.read_text().split("frames=root/'poses'")[0],str(src),'exec'),ns)
root=Path(__file__).resolve().parent
for label,fps in [('A',8),('B',12)]:
 dest=root/label; dest.mkdir(exist_ok=True)
 for i in range(round(5.5*fps)):
    target=dest/f'{i+1:03}.png'
    if not target.exists():ns['draw'](i/fps).save(target)
