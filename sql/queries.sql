SELECT recordatorio, COUNT(*) AS citas, ROUND(AVG(estado='No asistió'),3) AS pct_no_asistencia FROM citas GROUP BY recordatorio;
SELECT modalidad, COUNT(*) AS citas, ROUND(AVG(estado='No asistió'),3) AS pct_no_asistencia FROM citas GROUP BY modalidad;
SELECT paciente_id, MAX(sesion_n) AS sesiones FROM citas GROUP BY paciente_id;
