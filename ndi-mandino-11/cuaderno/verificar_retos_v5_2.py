from itertools import product, permutations, combinations
import json
from pathlib import Path
out={}
# Rows (top, lower); three columns, seals and crossed rope from the final image.
cols=((('star',1),('circle',0)),(('moon',0),('star',1)),(('moon',1),('circle',0)))
def bundles(distinct=True, crossed=True):
 return [z for z in product(range(2),repeat=3) if (not distinct or len({cols[i][z[i]][0] for i in range(3)})==3) and (not crossed or sum(cols[i][z[i]][1] for i in range(3))==2)]
assert bundles()==[(1,1,0)]
assert len(bundles(distinct=False))>1 and len(bundles(crossed=False))>1
assert [z for z in bundles(crossed=False) if z[2]==1]==[(0,0,1)]
assert sum(cols[i][z][1] for i,z in enumerate((0,0,1)))==1
out['C02']={'solutions':bundles(),'without_unique_seals':bundles(distinct=False),'without_two_crosses':bundles(crossed=False)}
# Positions: near, far, beside boulder. The starting occupants in the picture.
pairs=list(combinations(range(3),2))
def moves(no_hood=True):
 wins=[]
 for a,b in product(pairs,repeat=2):
  pos=['Elian','Mara','Capucha']
  if no_hood and any(pos[i]=='Capucha' for i in a):continue
  for i,j in (a,b):pos[i],pos[j]=pos[j],pos[i]
  if pos[1]=='Elian' and pos[2]=='Mara':wins.append((a,b))
 return wins
assert moves()==[((0,1),(0,2))]
assert len(moves(False))>1
out['C05']={'solutions':moves(),'without_first_swap_restriction':moves(False)}
# Let a be the mass of one apple, v that of the cup. J = v+a.
assert all(v+a>2*a for a,v in product(range(1,100),repeat=2) if v>a)
assert 150>100 and 250>100 and 150<200<250
out['C08']={'formula':'J = V + A, V > A => J > 2A','two_apples_vs_cup_examples':[(100,150),(100,250)]}
# Four separate paths as observed from left to right on the printed map.
roads={1:(True,True,False),2:(True,True,True),3:(True,False,True),4:(False,True,True)}
conditions=('pozo','puente de piedra','sin escaleras')
assert [r for r,x in roads.items() if all(x)]==[2]
assert all(sum(x)==2 for r,x in roads.items() if r!=2)
ignore={c:[r for r,x in roads.items() if all(p for j,p in enumerate(x) if j!=i)] for i,c in enumerate(conditions)}
assert ignore=={'pozo':[2,4],'puente de piedra':[2,3],'sin escaleras':[1,2]}
out['C11']={'conditions':conditions,'roads':roads,'solutions':[2],'if_one_condition_is_ignored':ignore}
# Order on the illustrated shelf: upper left/middle/right, lower left/right.
observed={
 'olas':(True,True,True),
 'zigzag':(True,True,False),
 'un asa':(True,False,False),
 'sin cuerda':(False,False,True),
 'remendada':(False,False,False),
}
assert all(sum(int(p[i]) for p in observed.values())>=2 for i in range(3))
assert [n for n,p in observed.items() if sum(p)==2]==['zigzag']
assert [n for n,p in observed.items() if sum(p)==3]==['olas']
assert [n for n,p in observed.items() if p[0] and p[1]]==['olas','zigzag']
out['C14']={'clues':['arriba','franja pintada','extremo izquierdo de su estante'],'truth_table':observed,'exactly_one_wrong':{'jar':'zigzag','false_clue':'extremo izquierdo de su estante'},'all_true':'olas'}
Path('CONTROL_RETOS_V5_2.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
