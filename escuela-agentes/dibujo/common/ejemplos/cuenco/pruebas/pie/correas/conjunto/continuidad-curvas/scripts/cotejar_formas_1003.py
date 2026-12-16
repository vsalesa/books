"""Reproduce the 1003 metrics; run with ORIGINAL 999 1003 OUTPUT.csv.
Needs the historical diagnostic scripts in this directory."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile

FILES = {
 "A2": ("arco_a2_1002", "1002"),
 "A3": ("retorno_asiento_1002", "1002"),
 "A5": ("limites_receptor_1002", "1002"),
 "B1": ("junta_y_receptor_1002", "1002"),
 "B4": ("salida_b4_1002", "1002"),
 "C2": ("junta_y_receptor_1002", "1002"),
 "C3": ("frente_visible_c3", "1001"),
 "C4": ("vuelta_talon_1002", "1002"),
 "D3": ("vuelta_talon_1002", "1002"),
 "D4": ("retorno_asiento_1002", "1002"),
}
def run(original,base,trial,out):
    inputs={}
    with tempfile.TemporaryDirectory() as work:
        for name,_ in dict.fromkeys(FILES.values()):
            result=Path(work)/f"{name}.csv"
            subprocess.run([sys.executable,str(Path(__file__).with_name(f"{name}.py")),
                            original,base,trial,str(result)],check=True)
            with result.open(newline="") as stream:
                inputs[name]=list(csv.DictReader(stream))
    def row(ident,name,units,keep,calc):
        table,label=FILES[ident]
        return (ident,name,units,*(calc([r for r in inputs[table]
                   if r["image"]==i and keep(r)]) for i in ("original","999",label)))
    def single(col):
        def read(rr):
            assert len(rr)==1
            return float(rr[0][col]) if rr[0][col] else ""
        return read
    def st(r,id,v):
        return r["id"]==id and r["station"]==v and float(r["sigma"])==1 and r["shift"]=="0"
    def h(r,id,v):
        return r["id"]==id and r["y"]==v and float(r["sigma"])==1 and r["dy"]=="0"
    def u(r,id,v):
        return r["zone"]==id and r["x"]==v and float(r["sigma"])==1.15
    results=[
        row("A2","dominant upper transition x1063/68/73","probes /27",
            lambda r:r["x"] in ("1063","1068","1073"),
            lambda rr:sum(float(r["upper_gradient"])<float(r["lower_gradient"]) for r in rr)),
        row("A3","trough x at y346","px",lambda r:st(r,"A3","346"),single("turn")),
        row("A5","footbed minus tab at x1068","Y",lambda r:r["id"]=="A5" and r["x"]=="1068"
            and float(r["sigma"])==1 and r["shift_y"]=="0",single("delta32")),
        row("B1","rise y at x1125 sigma 1.15","px",lambda r:u(r,"B1","1125"),single("rise_y")),
        row("B4","min gradient after brighter seat","probes >=0 /36",lambda r:True,
            lambda rr:sum(float(r["dip"])>=0 for r in rr)),
        row("C2","rise y at x1209 sigma 1.15","px",lambda r:u(r,"C2","1209"),single("rise_y")),
        row("C3","both faces >=20 in y228..240","rows / 13",lambda r:228<=int(r["y"])<=240,
            lambda rr:sum(int(r["fixed_pass"]) for r in rr)),
        row("C4","exterior edge at y216","px",lambda r:h(r,"C4","216"),single("x")),
        row("D3","inner leather-side rise at y304","Y/px",lambda r:h(r,"D3","304"),single("next_gradient")),
        row("D4","rise at x1264","Y/px",lambda r:st(r,"D4","1264"),single("turn_value")),
    ]
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("id","metric","unit","original","999","1003"))
        writer.writerows(results)
if __name__=="__main__":
    run(*sys.argv[1:])
