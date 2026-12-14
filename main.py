"""Orquestador del flujo SaludDigital_2026: ejecuta los notebooks de scripts/."""
from pathlib import Path
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

SCRIPTS = Path(__file__).resolve().parent / "scripts"

FASES = {
    "1": ("Crear carpetas",            "1_Crear_Carpetas.ipynb"),
    "2": ("Crear base.csv",  "2_Crear_Estructura.ipynb"),
    "3": ("Generar datos aleatorios",  "3_Generar_Data_Turismo.ipynb"),
    "4": ("Proceso ETL",               "4_Proceso_ETL.ipynb"),
    "5": ("Cargar en MongoDB",         "5_Loading_MongoDB.ipynb"),
    "6": ("Reportes",                  "6_Reportes.ipynb"),
}

def ejecutar(nombre):
    ruta = SCRIPTS / nombre
    print("Ejecutando", nombre)
    try:
        nb = nbformat.read(ruta, as_version=4)
        ExecutePreprocessor(timeout=None, kernel_name="python3").preprocess(
            nb, {"metadata": {"path": str(SCRIPTS)}})      # se ejecuta dentro de scripts/
        print(nombre, "OK")
        return True
    except Exception as e:
        print("Error en", nombre, e)
        return False

def main():
    print("SaludDigital_2026 - Menu")
    for k, (desc, _) in FASES.items():
        print(f"{k}. {desc}")
    print("7. Ejecutar TODO\n0. Salir")
    op = input("Opcion: ").strip()
    if op in FASES:
        ejecutar(FASES[op][1])
    elif op == "7":
        for k in FASES:
            if not ejecutar(FASES[k][1]):
                break                       # si falla una fase se detiene
    else:
        print("Saliendo")

if __name__ == "__main__":
    main()
