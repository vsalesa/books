import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
dir=Path(__file__).parent
rows=list(csv.DictReader((dir/'PROGRESO_DESTACA_V5_16_CANDIDATA.csv').open()))
x=np.arange(len(rows))
y=np.array([int(r['acumulado_4_locales']) for r in rows])
assert list(np.diff(y,prepend=0))==[int(r['nuevos_4_locales']) for r in rows] and y[-1]==17
paper='#faf6ec'; ink='#192e35'; dim='#4d6267'; green='#116e61'; orange='#9b4a30'; grid='#ddd6c9'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.facecolor':paper,'figure.facecolor':paper,'text.color':ink,'axes.labelcolor':ink,'xtick.color':dim,'ytick.color':dim})
fig=plt.figure(figsize=(7.1,9.25),dpi=170)
def put(x,y,text,size,**kw):fig.text(x,y,text,fontsize=size,**kw)
put(.09,.955,'EL PEQUEÑO GRAN VENDEDOR  /  V5.16 CANDIDATA',10,color=green,fontweight='bold')
put(.09,.910,'Camino a «Destaca»',27,fontweight='bold')
put(.09,.867,'17 valoraciones locales de 4 (+5). Sin un 4 global.',12,color=dim)
put(.09,.825,'Pasada de línea: 12 de 15 capítulos revisados.',11,color=dim)
put(.09,.778,'1  ·  EVOLUCIÓN POR VERSIÓN',11,fontweight='bold')
put(.09,.751,'Valoraciones locales de 4 registradas, acumuladas',10,color=dim)
ax=fig.add_axes([.09,.515,.835,.207])
ax.step(x,y,where='post',color=green,lw=2.5)
ax.fill_between(x,y,step='post',color=green,alpha=.09)
hot=np.where(np.diff(y,prepend=0)>0)[0]
ax.scatter(x[hot],y[hot],s=25,color=green,zorder=3)
ax.scatter(x[-1],y[-1],s=55,facecolor=paper,edgecolor=green,lw=2,zorder=3)
ax.text(x[-1]+.18,y[-1],str(y[-1]),ha='left',va='center',color=green,fontsize=13,fontweight='bold')
ax.set_xlim(-.12,14.08);ax.set_ylim(-.3,18.3)
ax.set_yticks([0,4,8,12,16]);ax.grid(axis='y',color=grid,linewidth=.7)
ticks=[0,2,4,6,8,10,12,13]
ax.set_xticks(ticks);ax.set_xticklabels([rows[i]['version'].replace(' candidata', '*') for i in ticks],fontsize=9)
ax.tick_params(length=0,pad=6)
for s in ax.spines.values():s.set_visible(False)
put(.09,.465,'* V5.16 es prosa candidata, todavía no maquetada.',9.5,color=dim)
put(.09,.412,'2  ·  NOTAS DE CONJUNTO VIGENTES (V5.15)',11,fontweight='bold')
put(.09,.386,'3 = Cumple    ·    4 = Destaca',10,color=dim)
labels=[('Estructura y causalidad',3),('Personajes y agencia',3),('Voz, estilo y ritmo',3),('Cierres',3),('Adecuación al lector (interna)',3),('Composición de lectura',3),('Preparación para imprenta',2)]
for i,(name,score) in enumerate(labels):
    t=.349-i*.034
    put(.09,t,name,11,va='center')
    for j in range(1,5):
        cx=.581+(j-1)*.067
        fig.add_artist(plt.Rectangle((cx,t-.008),.050,.016,transform=fig.transFigure,facecolor=(green if score==3 else orange) if j<=score else '#e6dfd0',linewidth=0))
    put(.870,t,f'{score} / 4',11,va='center',fontweight='bold',color=green if score==3 else orange)
put(.09,.103,'Sin evaluar: lectura real, cotejo estilístico integral',10,color=dim)
put(.09,.078,'y derechos. El PDF vigente sigue siendo V5.15.',10,color=dim)
put(.09,.039,'Fuentes: balance V5.15 y revisiones de línea V5.16 · Books',8.5,color=dim)
fig.savefig(dir/'PROGRESO_DESTACA_V5_16_CANDIDATA.png',facecolor=paper)
