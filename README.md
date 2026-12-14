# Proyecto Big Data – Análisis de Pacientes, MongoDB y GitHub

## Descripción General

El proyecto simula un caso real del sector Salud, desde la creación y depuración de datos, hasta su almacenamiento en una base de datos NoSQL y visualización analítica, aplicando buenas prácticas de versionamiento con GitHub e integración continua con Jenkins.

## Estructura del Proyecto

```bash
SaludDigital_2026/
│
├── data/
│   └── pacientes.csv
│   └── base.csv
│
├── database/
│   └── pacientes_clean.csv
│
├── reports/
│   └── pacientes_atendidos_por_servicio.png
│   └── distribución_por_sexo.png
│   └── distribución_de_edades.png
│   └── promedio_de_montos_por_distrito.png
│
├── ci/
│   └── job_jenkins1.png
│   └── job_jenkins2.png
│   └── job_jenkins3.png
│   └── job_jenkins4.png
│   └── job_jenkins5.png
│
├── git/
│   └── 1er_commit.png
│   └── 2do_commit.png
│   └── 3er_commit.png
│   └── 4to_commit.png
│   └── 5to_commit.png
│   └── 6to_commit.png
│
├── scripts/
│   └── 1_Crear_Carpetas.ipynb
│   └── 2_Crear_Estructura.ipynb
│   └── 3_Generar_Data_Turismo.ipynb
│   └── 4_Proceso_ETL.ipynb
│   └── 5_Loading_MongoDB.ipynb
│   └── 6_Reportes.ipynb
│
├── main.py
├── README.md
```

## Fases del Proyecto

- Fase 1 – Creación de Archivos: carpetas data, database, reports, ci, git y scripts con os y pathlib.
- Fase 2 – Definición de Esquema: archivo base.csv.
- Fase 3 – Generación de Datos Aleatorios: pacientes.csv con 100000 registros, con nulos, NA y duplicados.
- Fase 4 – ETL: eliminar duplicados, rellenar nulos, formatear fechas y validar tipos. Se guarda pacientes_clean.csv.
- Fase 5 – Carga en MongoDB: base de datos SaludDigital_2026, colección pacientes.
- Fase 6 – Visualización: pacientes por servicio, distribución por sexo, distribución de edades y promedio de montos por distrito.

## Resultados y Conclusiones

- De 100500 registros quedaron 100000 limpios, sin nulos ni duplicados.
- Medicina General es el servicio con más atenciones (21545), en parte porque se usó para rellenar los servicios vacíos.
- La atención por sexo es pareja (M 47.1%, F 47.0%) y un 5.9% no tiene el dato.
- La edad promedio es 47.5 años.
- El monto promedio casi no cambia por distrito (entre S/ 231.94 y S/ 233.52); depende más del servicio.

## Autor

```bash
Proyecto desarrollado aplicando conceptos de Big Data, Vs Code, Python, MongoDB y Jenkins.
Brayan Jhoan Rojas Chuquilín
Fecha: 14.12.2026
```
