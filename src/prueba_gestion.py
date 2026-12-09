
from pathlib import Path

from gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo
)

# Obtener la ruta principal del proyecto
ruta = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "dispositivos.json"
)

# Cargar los dispositivos
dispositivos = cargar_dispositivos(ruta)

# Buscar el dispositivo con ID 1
resultado = buscar_dispositivo(dispositivos, 1)

# Mostrar el resultado
print("Dispositivo encontrado:")
print(resultado)
