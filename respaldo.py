import os
import shutil
from datetime import datetime

ORIGEN = "configs"

def respaldar():
    fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    destino = os.path.join("respaldos", fecha)
    os.makedirs(destino, exist_ok=True)

    archivos = [f for f in os.listdir(ORIGEN) if f.endswith(".txt")]
    for archivo in archivos:
        shutil.copy2(os.path.join(ORIGEN, archivo), destino)
        print(f"Respaldado: {archivo}")

    print(f"Listo: {len(archivos)} archivos guardados en {destino}")

if __name__ == "__main__":
    respaldar()