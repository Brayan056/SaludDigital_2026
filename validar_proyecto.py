# validacion del proyecto para Jenkins
import csv, json, sys
from pathlib import Path

base = Path(__file__).parent
errores = []

for carpeta in ["data", "database", "reports", "scripts"]:
    if not (base / carpeta).is_dir():
        errores.append(f"Falta la carpeta {carpeta}/")

for nb in sorted((base / "scripts").glob("*.ipynb")):
    try:
        json.loads(nb.read_text(encoding="utf-8"))
        print(f"OK notebook: {nb.name}")
    except Exception as e:
        errores.append(f"Notebook dañado {nb.name}: {e}")

limpio = base / "database" / "pacientes_clean.csv"
if limpio.exists():
    with open(limpio, encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    vacios = sum(1 for r in filas for v in r.values() if v in ("", "NA"))
    print(f"OK pacientes_clean.csv: {len(filas)} filas, {vacios} vacios")
    if vacios:
        errores.append("pacientes_clean.csv todavia tiene vacios")
else:
    errores.append("Falta database/pacientes_clean.csv")

for png in ["pacientes_atendidos_por_servicio.png", "distribución_por_sexo.png",
            "distribución_de_edades.png", "promedio_de_montos_por_distrito.png"]:
    if not (base / "reports" / png).exists():
        errores.append(f"Falta reports/{png}")

if errores:
    print("\n".join("ERROR " + e for e in errores))
    sys.exit(1)
print("Proyecto validado correctamente")
