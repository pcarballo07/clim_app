import json
import os
from logger import logger
path_file = "data/mock_real.json"

def download(path: str = path_file) -> list:
    """Lee el archivo JSON si el archivo no existe, devuelve una lista vacía 
        y registra un mensaje de error. 
    Args:
        path (str): Ruta del archivo JSON a leer. Por defecto, "data/mock_real.json".
    Returns:
        list: Lista de diccionarios con los datos del JSON.
    """
    # 1. Si el archivo no existe, devolvemos una lista vacía para evitar errores
    if not os.path.exists(path):
        print(f"❌ No encuentro el archivo. Python busca en: {os.path.abspath(path)}")
        return []
    
    try:
        with open(path, "r", encoding="utf-8") as archivo:
            data = json.load(archivo)
            logger.info(f"Datos cargados correctamente desde {path} (Total: {len(data)} registros).")
            return data
    except json.JSONDecodeError:
        # Si el archivo está vacío o corrupto, devolvemos lista vacía
        logger.error(f"Error al decodificar el archivo {path}.")
        return []


def save_data(datos: list, path: str) -> None:
    """Guarda la lista actualizada en el JSON y registra errores si falla la escritura.
    Args:
        datos (list): Lista de diccionarios con los datos a guardar.
        path (str): Ruta del archivo JSON donde se guardarán los datos.
    Returns:
        None    
    """
    try:
        with open(path, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        logger.info(f"Datos persistidos correctamente en {path} (Total: {len(datos)} registros).")
    except Exception as e:
        logger.error(f"Error crítico al guardar datos en {path}: {e}", exc_info=True)
        print("❌ Error técnico al guardar los datos. Revisa logs/clim_app.log.")



