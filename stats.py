# stats.py

# Tupla con las claves numéricas exactas tal como están guardadas en data/mock_real.json
INDICATORS = ("temperatura", "humedad", "viento", "lluvia")


def calculate_indicator_metrics(records: list[dict], indicator: str) -> dict | None:
    """
    Calcula los valores mínimo, máximo y medio de un indicador meteorológico concreto
    (por ejemplo, 'temperatura') a partir de una lista de registros climáticos.
    Args:
        records (list[dict]): Lista de diccionarios con los datos meteorológicos.
        indicator (str): Nombre del indicador a analizar (ej. 'temperatura').
    Returns:
        dict | None: Diccionario con las métricas calculadas o None si no hay registros.
    """
    # Devolvemos None si la lista está vacía para evitar un error de división por cero (ZeroDivisionError)
    if not records:
        return None

    # Extraemos todos los valores numéricos del indicador elegido usando una comprensión de listas
    values = [float(record[indicator]) for record in records]

    # Calculamos las métricas principales usando funciones nativas de Python
    min_value = min(values)
    max_value = max(values)
    avg_value = round(sum(values) / len(values), 2)

    # Devolvemos un diccionario limpio con las estadísticas calculadas
    return {
        "min": min_value,
        "max": max_value,
        "avg": avg_value,
        "total_records": len(values),
    }


def calculate_full_summary(records: list[dict]) -> dict:
    """
    Recorre los 4 indicadores climáticos y devuelve un diccionario maestro
    con el mínimo, máximo y media de cada uno de ellos.
    Args:
        records (list[dict]): Lista de diccionarios con los datos meteorológicos.
    Returns:
        dict: Diccionario con las métricas de cada indicador (temperatura, humedad, viento, lluvia).    
    """
    # Si no hay registros, devolvemos un diccionario vacío
    if not records:
        return {}

    summary = {}
    # Reutilizamos la función de un solo indicador para no duplicar código (principio DRY)
    for indicator in INDICATORS:
        summary[indicator] = calculate_indicator_metrics(records, indicator)

    return summary


def display_console_summary(title: str, summary: dict) -> None:
    """Imprime las estadísticas meteorológicas calculadas en consola de forma limpia y legible.
    Args:
        title (str): Título descriptivo de los datos (ej. "Madrid Centro").
        summary (dict): Diccionario con las métricas de cada indicador.
        Returns:
            None
    """
    if not summary:
        print("ℹ️ Not enough data available to calculate statistics.")
        return

    # Diccionario auxiliar que relaciona las claves del JSON con sus etiquetas en inglés y unidades
    display_labels = {
        "temperatura": ("🌡️ Temperature", "°C"),
        "humedad": ("💧 Humidity", "%"),
        "viento": ("💨 Wind", "km/h"),
        "lluvia": ("🌧️ Rain", "mm"),
    }

    # Obtenemos el número total de registros analizados a partir del indicador de temperatura
    total = summary["temperatura"]["total_records"]
    print(f"\n📊 --- METRICAS: {title.upper()} ({total} registros) ---")

    # Recorremos el resumen e imprimimos cada fila alineada en columnas
    for indicator, metrics in summary.items():
        label, unit = display_labels[indicator]
        print(
            f"{label:<16} -> "
            f"Avg: {metrics['avg']} {unit} | "
            f"Min: {metrics['min']} {unit} | "
            f"Max: {metrics['max']} {unit}"
        )