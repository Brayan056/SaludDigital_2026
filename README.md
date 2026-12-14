# SaludDigital_2026 - Analisis de Pacientes con Python y MongoDB

## Herramientas
- Python, Pandas, NumPy y Matplotlib
- MongoDB y MongoDB Compass
- Visual Studio Code
- Git y GitHub
- Jenkins

## Estructura

```
SaludDigital_2026/
├── data/          pacientes.csv, base.csv
├── database/      pacientes_clean.csv
├── reports/       graficos y reporte tabular
├── ci/            capturas de Jenkins
├── git/           capturas de los commits
├── scripts/
│   ├── 1_Crear_Carpetas.ipynb
│   ├── 2_Crear_Estructura.ipynb
│   ├── 3_Generar_Data_Turismo.ipynb
│   ├── 4_Proceso_ETL.ipynb
│   ├── 5_Loading_MongoDB.ipynb
│   └── 6_Reportes.ipynb
├── main.py
├── validar_proyecto.py
├── requirements.txt
└── README.md
```

## Fases
1. Creacion de carpetas con os y pathlib.
2. Creacion de base.csv con las columnas: id_paciente, nombre, edad, sexo, distrito, servicio, fecha_atencion, monto.
3. Generacion de 100000 pacientes con datos vacios, NA, edades incorrectas, fechas en otro formato y 500 duplicados.
4. ETL: se eliminan duplicados, se corrigen datos, se rellenan nulos, se formatean las fechas y se validan los tipos.
5. Carga de los datos limpios en MongoDB (base SaludDigital_2026, coleccion pacientes).
6. Reportes: pacientes por servicio, distribucion por sexo, distribucion de edades y promedio de montos por distrito.
7. Jenkins clona el repositorio y ejecuta validar_proyecto.py.

## Como ejecutar
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
Se necesita MongoDB corriendo en localhost:27017.

## Conclusiones
- De 100500 registros quedaron 100000 limpios, sin nulos ni duplicados.
- Medicina General tiene mas atenciones (21545), en parte porque se uso para rellenar los servicios vacios.
- La atencion por sexo es pareja (M 47.1%, F 47.0%) y un 5.9% no tiene el dato registrado.
- La edad promedio es 47.5 años.
- El monto promedio casi no cambia por distrito (entre S/ 231.94 y S/ 233.52); depende mas del servicio.

## Autor
Brayan Jhoan Rojas Chuquilín - UNC - 14.12.2026
