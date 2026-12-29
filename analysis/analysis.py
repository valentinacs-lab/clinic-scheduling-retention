"""No-asistencia, recordatorios y retención de pacientes (datos sintéticos). Verificación pandas == SQL."""
import pandas as pd, numpy as np, json, sqlite3
d=pd.read_csv("data/citas.csv",parse_dates=["fecha"]); d["falto"]=(d.estado=="No asistió").astype(int)
rec=d.groupby("recordatorio").agg(citas=("falto","size"),pct_no=("falto","mean")).reset_index()
mod=d.groupby("modalidad").agg(citas=("falto","size"),pct_no=("falto","mean")).reset_index()
d["franja"]=np.where(d.hora.isin([8]),"8 h",np.where(d.hora.isin([18,19]),"18–19 h","Resto del día"))
fr=d.groupby("franja").agg(citas=("falto","size"),pct_no=("falto","mean")).reset_index()
# retención: % de pacientes que llegan a la sesión N
last=d.groupby("paciente_id").sesion_n.max(); pac=len(last)
ret=pd.DataFrame({"sesion":range(1,13)}); ret["pct_pacientes"]=[(last>=s).mean() for s in ret.sesion]
rr=d.merge(d.groupby("paciente_id").recordatorio.first().rename("rec_p"),left_on="paciente_id",right_index=True)
lastr=d.groupby("paciente_id").agg(n=("sesion_n","max"),rec=("recordatorio","first"))
retr=pd.DataFrame({"sesion":range(1,13)})
for r,nm in [(1,"con_recordatorio"),(0,"sin_recordatorio")]: retr[nm]=[(lastr[lastr.rec==r].n>=s).mean() for s in retr.sesion]
k=dict(pacientes=int(pac),citas=len(d),pct_no=float(d.falto.mean()),pct_asistio=float((d.estado=="Asistió").mean()),sesiones_pac=float(d.groupby("paciente_id").size().mean()),
 ret4=float((last>=4).mean()),ret1_2=float((last>=2).mean()),horas_perdidas=int(d.falto.sum()))
con=sqlite3.connect(":memory:"); d.drop(columns=["franja"]).to_sql("citas",con,index=False)
q=pd.read_sql("select recordatorio,count(*) c,sum(estado='No asistió') f from citas group by recordatorio order by recordatorio",con)
assert (q.c.values==rec.citas.values).all() and (q.f.values==(rec.pct_no*rec.citas).round().values).all(); print("SQL == pandas OK")
for n,t in [("recordatorio",rec),("modalidad",mod),("franja",fr),("retencion",ret),("retencion_recordatorio",retr)]: t.to_csv(f"analysis/{n}.csv",index=False)
json.dump(k,open("analysis/kpis.json","w"),indent=1)
print(k); print(rec.round(3)); print(mod.round(3)); print(fr.round(3)); print(retr.round(3).head(8))
