"""Datos SINTÉTICOS de un consultorio de psicología ficticio. No contiene pacientes ni información clínica real. Semilla fija."""
import numpy as np, pandas as pd
rng=np.random.default_rng(707); rows=[]
for pid in range(1,901):
    start=pd.Timestamp("2025-01-06")+pd.Timedelta(days=int(rng.integers(0,300)))
    mod=rng.choice(["Presencial","Virtual"],p=[.55,.45]); rec=rng.random()<.5   # recordatorio por WhatsApp (supuesto: 50% de la agenda)
    hour=int(rng.choice([8,9,10,11,14,15,16,17,18,19],p=[.07,.1,.1,.08,.08,.1,.12,.13,.14,.08]))
    n=1; d=start
    while True:
        # probabilidad de no asistir: más alta sin recordatorio, en presencial, a primera hora y a las 18-19 h (supuestos declarados)
        pn=.07+(.12 if not rec else 0)+(.04 if mod=="Presencial" else 0)+(.05 if hour in (8,18,19) else 0)
        est="No asistió" if rng.random()<pn else ("Cancelada" if rng.random()<.06 else "Asistió")
        rows.append((pid,d,hour,mod,int(rec),n,est))
        # deserción: tras cada cita el paciente continúa con probabilidad menor si faltó
        cont=.90-(.16 if est!="Asistió" else 0)-(.10 if (n<=2 and not rec) else 0)-(0.04 if n>=6 else 0)
        if rng.random()>cont or n>=24: break
        n+=1; d=d+pd.Timedelta(days=7*int(rng.choice([1,1,2])))
df=pd.DataFrame(rows,columns=["paciente_id","fecha","hora","modalidad","recordatorio","sesion_n","estado"])
df=df[df.fecha<"2025-12-31"].sort_values(["fecha","hora"]); df["dia"]=df.fecha.dt.day_name()
df.to_csv("data/citas.csv",index=False)
