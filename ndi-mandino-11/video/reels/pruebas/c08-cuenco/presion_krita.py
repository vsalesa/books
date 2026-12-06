"""Prueba controlada de presión nativa de Krita, sin imágenes importadas."""
import json, math, os, traceback
from pathlib import Path
from krita import Extension, InfoObject, Krita
from PyQt6.QtCore import QPointF, QTimer

out=Path(os.environ["KRITA_ARTE_OUT"])
class Demo(Extension):
    def __init__(self,parent):
        super().__init__(parent)
    def createActions(self,window):
        pass
    def setup(self):
        QTimer.singleShot(2600,self.begin)
    def begin(self):
        try:
            self.a=Krita.instance()
            self.w=self.a.activeWindow()
            if not self.w:
                QTimer.singleShot(1000,self.begin)
                return
            self.doc=self.a.createDocument(760,660,"C08 · Presión del pincel","RGBA","U8","sRGB-elle-V2-srgbtrc.icc",120.0)
            self.w.addView(self.doc)
            QTimer.singleShot(1300,self.draw)
        except Exception:
            (out/"krita-error.txt").write_text(traceback.format_exc())
    def draw(self):
        try:
            d=self.doc
            d.setBatchmode(True)
            hist=out/"fotogramas-presion"
            hist.mkdir(exist_ok=True)
            shots=0
            marks=0
            def snapshot():
                nonlocal shots
                d.refreshProjection()
                d.waitForDone()
                assert d.exportImage(str(hist/f"trazo-{shots:04d}.png"),InfoObject())
                shots+=1
            view=self.w.activeView()
            presets=self.a.resources("preset")
            choices=[(n,p) for n,p in presets.items() if "basic-5" in n.lower() and "size" in n.lower()]
            if not choices:
                raise RuntimeError("Sin Basic-5 Size; candidatos: "+str([x for x in presets if "basic" in x.lower()][:30]))
            name,preset=choices[0]
            view.setCurrentBrushPreset(preset)
            gray=view.foregroundColor()
            gray.setComponents([.14,.14,.14,1.0])
            view.setForeGroundColor(gray)
            layer=d.createNode("Pincel nativo · presión","paintlayer")
            d.rootNode().addChildNode(layer,None)
            d.setActiveNode(layer)
            assert hasattr(layer,"paintLine"),"Falta Node.paintLine en esta versión"
            snapshot()
            def line(x,y,z,t,a,b):
                nonlocal marks
                layer.paintLine(QPointF(x,y),QPointF(z,t),a,b,"ForegroundColor")
                d.waitForDone()
                marks+=1
                if marks<=3 or marks%18==0:
                    snapshot()
            view.setBrushSize(42.)
            line(105,92,651,92,.18,.18)
            line(105,158,651,158,.68,.68)
            line(105,224,651,224,.13,.94)
            # Mismo gesto de cuenco en segmentos con presión variable:
            # se levanta el pincel en la luz y se apoya en el lado de sombra.
            def cue(ps,press,sz):
                view.setBrushSize(sz)
                ex=[ps[0]]+list(ps)+[ps[-1]]
                def pt(q,t):
                    return tuple(.5*(2*q[1][k]+(-q[0][k]+q[2][k])*t+(2*q[0][k]-5*q[1][k]+4*q[2][k]-q[3][k])*t*t+(-q[0][k]+3*q[1][k]-3*q[2][k]+q[3][k])*t*t*t) for k in (0,1))
                for i in range(len(ps)-1):
                    q=ex[i:i+4]
                    t0=pt(q,0)
                    for j in range(1,11):
                        f=j/10
                        t1=pt(q,f)
                        a=press[i]+(press[i+1]-press[i])*(f-.1)
                        b=press[i]+(press[i+1]-press[i])*f
                        line(*t0,*t1,a,b)
                        t0=t1
            cue([(226,350),(270,313),(343,310),(433,339),(513,394),(535,430),(484,452),(397,429),(306,391),(245,370),(226,350)],
                [.24,.46,.17,.24,.41,.69,.78,.62,.47,.29,.26],7.)
            cue([(228,353),(216,415),(243,474),(307,527),(392,554),(458,542),(508,490),(535,429)],
                [.22,.58,.67,.87,.93,.72,.56,.45],8.)
            cue([(325,529),(353,558),(391,567),(437,557)], [.30,.71,.83,.18],5.)
            for j in range(29):
                u=j/28
                x=247+u*194
                y=469+26*math.sin(math.pi*u)
                cue([(x,y),(x+18,y+20),(x+28,y+30)], [.12,.26,.45],1.9)
            snapshot()
            assert d.saveAs(str(out/"PRESION_KRITA_C08.kra"))
            assert d.exportImage(str(out/"PRESION_KRITA_C08.png"),InfoObject())
            (out/"krita-ok.json").write_text(json.dumps({"preset":name,"presiones":[[.18,.18],[.68,.68],[.13,.94]],"ruta":"Node.paintLine","formato":[760,660],"capturas":shots,"trazos_nativos":marks}))
        except Exception:
            (out/"krita-error.txt").write_text(traceback.format_exc())
Krita.instance().addExtension(Demo(Krita.instance()))
