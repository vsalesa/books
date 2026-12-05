import ast,re
from pathlib import Path
src=ast.parse(Path('producir_h.py').read_text())
nodes=[n for n in src.body if (isinstance(n,ast.FunctionDef) and n.name in ('split','md_blocks','director')) or (isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='PAUSAS')]
exec(compile(ast.Module(body=nodes,type_ignores=[]),'test','exec'))
for f in sorted(Path('src').glob('*.md')):
    _, scenes=md_blocks(f.read_text()); n=0
    for i,sc in enumerate(scenes):
        for j,line in enumerate(sc):
            expect=split(line); d=[p for t,*_ in director(line,j if f.stem=='C01' and not i else j+2) for p in split(t,keep_dash=True)];assert ' '.join(d)==' '.join(expect),(f,line)
            n+=len(d)
    print(f.stem,n)
