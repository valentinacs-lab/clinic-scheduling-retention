"""Dashboard 07. Datos FICTICIOS (consultorio inventado). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); rec=pd.read_csv("analysis/recordatorio.csv"); mod=pd.read_csv("analysis/modalidad.csv"); fr=pd.read_csv("analysis/franja.csv"); rr=pd.read_csv("analysis/retencion_recordatorio.csv")
no=rec[rec.recordatorio==0].pct_no.iloc[0]; si=rec[rec.recordatorio==1].pct_no.iloc[0]
fig,bg=new()
header(bg,"07 · Clinic Scheduling & Retention","Los recordatorios reducen a la mitad las inasistencias a consulta",
 "Consultorio de psicología (ficticio) · 900 pacientes, 5.095 citas, 2025 · datos sintéticos, ver README")
kpis(bg,[("Pacientes",f"{k['pacientes']:,}".replace(",","."),f"{k['sesiones_pac']:.1f} citas por paciente",BLUE),("Citas agendadas",f"{k['citas']:,}".replace(",","."),f"{k['pct_asistio']*100:.0f}% asistió",BLUE),
 ("No asistencia",f"{k['pct_no']*100:.1f}%",f"{k['horas_perdidas']} citas perdidas por inasistencia",RED),("Retención a la sesión 4",f"{k['ret4']*100:.0f}%",f"{k['ret1_2']*100:.0f}% regresa a la sesión 2",TEAL)])
ax=panel(fig,bg,60,370,1000,530,"No asistencia por factor de agenda (% de citas)","Lo que más pesa es el recordatorio, no el horario",pad=(170,86,110,34))
items=[("Sin recordatorio",no,RED),("Con recordatorio",si,TEAL),("Presencial",mod[mod.modalidad=="Presencial"].pct_no.iloc[0],AMB),("Virtual",mod[mod.modalidad=="Virtual"].pct_no.iloc[0],BLUE),
 ("18–19 h",fr[fr.franja=="18–19 h"].pct_no.iloc[0],AMB),("Resto del día",fr[fr.franja=="Resto del día"].pct_no.iloc[0],BLUE)][::-1]
ax.barh([i[0] for i in items],[i[1]*100 for i in items],color=[i[2] for i in items],height=.56)
for j,(a,v,c) in enumerate(items): ax.text(v*100+.5,j,f"{v*100:.1f}%".replace(".",","),va="center",color=TXT,fontsize=13,fontweight="bold")
ax.set_xlim(0,31); ax.set_xticks([]); ax.tick_params(labelsize=13,colors=TXT)
note(ax,(no*100-1,5),(16.5,4.1),f"{no/si:.1f}× más inasistencias sin recordatorio".replace(".",","),RED)
ax=panel(fig,bg,1084,370,776,530,"Retención: % de pacientes que llega a cada sesión","Con recordatorio la curva se mantiene más arriba",pad=(60,86,40,60))
s=rr.sesion; ax.plot(s,rr.con_recordatorio*100,color=TEAL,lw=3.4,marker="o",ms=7); ax.plot(s,rr.sin_recordatorio*100,color=RED,lw=3.4,marker="o",ms=7)
ax.set_xticks(range(1,13)); ax.set_xlabel("Sesión",color=MUT,fontsize=12); ax.set_ylim(0,105); ax.set_yticks([0,25,50,75,100]); ax.set_yticklabels([f"{v}%" for v in [0,25,50,75,100]]); grid(ax)
a,b=rr.con_recordatorio[3]*100,rr.sin_recordatorio[3]*100
ax.text(8.3,rr.con_recordatorio[7]*100+9,"Con recordatorio",color=TEAL,fontsize=12.5,fontweight="bold"); ax.text(2.4,20,"Sin recordatorio",color=RED,fontsize=12.5,fontweight="bold")
note(ax,(4,(a+b)/2),(5.6,88),f"Sesión 4: {a:.0f}% vs {b:.0f}%",AMB)
strip(bg,"Qué haría","1) Recordatorio automático (WhatsApp) para el 100% de las citas, con confirmación.   2) Llamar tras una inasistencia en las primeras 2 sesiones.")
footer(bg,"Datos sintéticos (data/generate_data.py, semilla fija); el efecto del recordatorio es un supuesto del generador, declarado en el README. Validar con una prueba piloto.")
fig.savefig("dashboard/clinic_dashboard.png",dpi=100,facecolor=BG)
