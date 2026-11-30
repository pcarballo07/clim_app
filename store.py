import json
import os

path_file = "data/mock_real.json"

def download(path: str = path_file) -> list:
    """Lee el archivo JSON y devuelve una lista de diccionarios."""
    # 1. Si el archivo no existe, devolvemos una lista vacía para evitar errores
    if not os.path.exists(path):
        print(f"❌ No encuentro el archivo. Python busca en: {os.path.abspath(path)}")
        return []
    
    try:
        with open(path, "r", encoding="utf-8") as archivo:
            data = json.load(archivo)
            print(f"✅ Archivo {path} cargado correctamente.")
            return data
    except json.JSONDecodeError:
        # Si el archivo está vacío o corrupto, devolvemos lista vacía
        return []


def save_data(datos: list, path: str) -> None:
    """Guarda la lista actualizada en el JSON."""
    with open(path, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

# Definimos la función para consultar y filtrar el histórico por zona/estación
def search():
    # Imprimimos el encabezado de la sección
    print("\n--- SEARCH HISTORY BY ZONE ---")
    
    # 1. Reutilizamos el selector numerado de estaciones para evitar errores de escritura
    selected_zone = get_valid_zone()
    print(f"\n🔍 Filtering records for '{selected_zone}'...")
    
    # 2. Cargamos todos los datos actuales desde el archivo JSON
    all_records = download(FILE_PATH)
    
    # 3. Filtramos la lista quedándonos solo con los registros de la estación elegida
    filtered_records = [
        record for record in all_records 
        if record["zona"].lower() == selected_zone.lower()
    ]
    
    # 4. Mostramos los resultados encontrados por consola
    if filtered_records:
        print(f"📂 Found {len(filtered_records)} record(s) for {selected_zone}:\n")
        for r in filtered_records:
            print(
                f"📅 {r['fecha']} | "
                f"🌡️ {r['temperatura']}°C | "
                f"💧 {r['humedad']}% | "
                f"💨 {r['viento']} km/h | "
                f"🌧️ {r['lluvia']} mm"
            )
    else:
        print(f"ℹ️ No records found yet for '{selected_zone}'.")    