# Clinic Scheduling & Retention

> **Inasistencias y continuidad de pacientes: qué agenda protege los ingresos de un consultorio**
> ⚠️ **Proyecto de portafolio demostrativo.** Todos los datos son **sintéticos** (generados con `data/generate_data.py`, semilla fija). No hay clientes, pacientes, casos ni empresas reales.

![Dashboard](dashboard/clinic_dashboard.png)

## Problema de negocio
Un consultorio de psicología pierde ingresos por citas a las que el paciente no asiste y por pacientes que abandonan el proceso en las primeras sesiones. El objetivo es identificar qué factores de la agenda explican ambos fenómenos y qué intervención es la más rentable.

## Datos y origen
5.095 citas simuladas de 900 pacientes ficticios durante 2025 (`data/citas.csv`): fecha, hora, modalidad, recordatorio, número de sesión y estado. **No contiene información clínica ni datos de personas reales.** Los efectos del recordatorio, la modalidad y el horario son **supuestos declarados** en `generate_data.py`.

## Herramientas y metodología
Python (pandas, numpy, matplotlib), SQL (sqlite) para la verificación y medidas DAX para Power BI. Tasa de no asistencia por factor y curvas de retención por número de sesión.

## Hallazgos
- 15,5% de las citas son inasistencias (790 citas perdidas).
- Sin recordatorio la inasistencia es 22,1%; con recordatorio, 10,4% (2,1 veces menos).
- La modalidad presencial (17,8%) y la franja 18–19 h (19,5%) también concentran inasistencias, pero con menos peso que el recordatorio.
- 57% de los pacientes llega a la sesión 4; con recordatorio, 65% frente a 49% sin recordatorio.

## Recomendaciones
1. Automatizar el recordatorio con confirmación para todas las citas.
2. Contactar al paciente tras una inasistencia en las primeras dos sesiones.
3. Ofrecer modalidad virtual en las franjas de mayor inasistencia.

## Límites
- Datos sintéticos: los resultados reflejan los supuestos del generador y demuestran el método, no el comportamiento real de pacientes.
- Asociación, no causalidad: validar con una prueba piloto antes de decidir.

## Estructura
```
data/        generador y dataset sintético
analysis/    analysis.py + tablas resultado
sql/         consultas de verificación
powerbi/     medidas DAX
dashboard/   build_dashboard.py + style.py + PNG
```

## Cómo reproducirlo
```bash
pip install -r requirements.txt
python data/generate_data.py
python analysis/analysis.py
python dashboard/build_dashboard.py
```
El análisis incluye una verificación cruzada (pandas contra SQL) y medidas DAX listas para Power BI en `powerbi/`.

*Autora: Valentina Castelar Saavedra · [LinkedIn](https://www.linkedin.com/in/valecastelarsaavedra/)*
