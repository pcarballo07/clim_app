from datetime import datetime, date
from logger import logger


# Constante de tipo diccionario que relaciona el nombre de cada estación con su código oficial AEMET
MADRID_STATIONS = {
    "Madrid Centro": "3195",        # Estación de Madrid, Parque del Retiro
    "Madrid Barajas": "3129",       # Estación de Madrid, Aeropuerto
    "Getafe": "3200",               # Estación de Getafe
    "Alcalá de Henares": "3170Y",   # Estación de Alcalá de Henares
    "Aranjuez": "3100B",            # Estación de Aranjuez
    "Colmenar Viejo": "3191E",      # Estación de Colmenar Viejo
    "Navacerrada": "2462",          # Estación del Puerto de Navacerrada
}


# Definimos una función que recibe una lista de registros, una fecha y una zona, y devuelve True o False
def is_duplicate(data: list, date: str, zone: str) -> bool:
    """ Comprueba si ya existe un registro guardado para esa misma fecha y zona.
    Args:
        data (list): Lista de diccionarios con los registros históricos.
        date (str): Fecha a comprobar en formato AAAA-MM-DD.
        zone (str): Nombre de la zona a comprobar (ej. "Madrid Centro").
        Returns:
            bool: True si ya existe un registro con esa fecha y zona, False si no existe.
    """
    # Recorremos uno por uno cada diccionario (registro) dentro de la lista histórica
    for record in data:
        # Comprobamos si coincide la fecha exacta Y el nombre de la zona (pasando ambos a minúsculas)
        if record["fecha"] == date and record["zona"].lower() == zone.lower():
            # Si encontramos coincidencia, devolvemos True inmediatamente (sí está duplicado)
            return True
    # Si termina todo el bucle sin encontrar coincidencias, devolvemos False (no está duplicado)
    return False


# Definimos una función sin parámetros que devolverá un texto (str) con la zona válida
def get_valid_zone() -> str:
    """Muestra las estaciones de Madrid disponibles y devuelve el nombre oficial elegido.
    Returns:
        str: Nombre de la zona seleccionada por el usuario (ej. "Madrid Centro").
    """
    # Extraemos solo las claves (nombres) del diccionario y las convertimos en una lista ordenada
    zone_names = list(MADRID_STATIONS.keys())
    
    # Imprimimos un encabezado visual en la consola
    print("\n--- ZONAS DISPONIBLES ---")
    
    # Recorremos la lista obteniendo a la vez un número de índice empezando en 1 y el nombre de la estación
    for index, name in enumerate(zone_names, start=1):
        # Buscamos el código AEMET correspondiente a ese nombre dentro del diccionario
        station_code = MADRID_STATIONS[name]
        # Mostramos por pantalla la opción numerada (ej. "1. Madrid Centro (AEMET Station: 3195)")
        print(f"{index}. {name} (AEMET Station: {station_code})")
        
    # Iniciamos un bucle infinito que se repetirá hasta que el usuario elija una opción válida
    while True:
        # Abrimos un bloque seguro para atrapar errores si el usuario no escribe un número entero
        try:
            # Pedimos el dato, quitamos espacios sobrantes (.strip()) y lo convertimos a entero (int)
            choice = int(input(f"\nSelecciona una estación (1-{len(zone_names)}): ").strip())
            
            # Comprobamos si el número elegido está entre 1 y el total de estaciones disponibles (7)
            if 1 <= choice <= len(zone_names):
                # Restamos 1 porque las listas en Python empiezan en 0, y devolvemos el nombre elegido
                return zone_names[choice - 1]
            # Registramos en el archivo de log (nivel WARNING) que el número de estación está fuera de rango
            logger.warning(f"Intento de estación fuera de rango: {choice}")
            # Si el número estaba fuera de rango (ej. 0 o 9), avisamos y el bucle vuelve a empezar
            print(f"❌ Error: Por favor, elige un número entre 1 y {len(zone_names)}.")
        # Si la conversión int() falló porque escribió letras o dejó vacío, capturamos el ValueError
        except ValueError:
            # Registramos en el archivo de log (nivel WARNING) que el usuario escribió texto en lugar de un número
            logger.warning("Entrada no numérica al seleccionar estación.")
            # Mostramos un mensaje claro sin que el programa se cierre y volvemos a pedir el dato
            print("❌ Error: Debes ingresar un número válido (e.g., 1).")


# Definimos la función que pedirá y validará la temperatura devolviendo un número decimal (float)
def get_valid_temperature() -> float:
    """Pide la temperatura por consola y valida que esté en un rango lógico (-20°C a 50°C).
    Returns:
        float: Temperatura válida introducida por el usuario.
    """
    # Bucle infinito hasta lograr una temperatura válida
    while True:
        # Bloque seguro contra entradas que no sean números
        try:
            # Leemos texto, quitamos espacios, cambiamos comas por puntos y convertimos a decimal (float)
            temp = float(input("Enter temperature (°C): ").strip().replace(",", "."))
            # Verificamos que la temperatura esté dentro de los límites lógicos permitidos
            if -20.0 <= temp <= 50.0:
                # Si es válida, salimos de la función entregando el valor
                return temp
            # Registramos en el archivo de log (nivel WARNING) que la temperatura está fuera del rango permitido
            logger.warning(f"Temperatura inválida fuera de rango: {temp}°C")
            # Si está fuera de rango (ej. 80°C), mostramos el error y repetimos el bucle
            print("❌ Error: La temperatura debe estar entre -20.0°C y 50.0°C.")
        # Si el usuario escribió texto (ej. "calor"), atrapamos el fallo aquí
        except ValueError:
            # Registramos en el archivo de log (nivel WARNING) que el usuario no escribió un número válido en temperatura
            logger.warning("Entrada no numérica en temperatura.")
            # Avisamos del error de formato y damos otra oportunidad
            print("❌ Error: Debes ingresar un número válido (e.g., 22.5).")


# Definimos la función que pedirá y validará la humedad devolviendo un decimal (float)
def get_valid_humidity() -> float:
    """Pide la humedad relativa y valida que esté entre 0% y 100%.
    Returns:
        float: Humedad válida introducida por el usuario.
    """
    # Bucle infinito hasta lograr una humedad válida
    while True:
        # Bloque seguro contra texto inválido
        try:
            # Leemos, limpiamos espacios, normalizamos coma a punto y convertimos a float
            humidity = float(input("Enter humidity (%): ").strip().replace(",", "."))
            # Comprobamos que el porcentaje sea físicamente posible (entre 0 y 100)
            if 0.0 <= humidity <= 100.0:
                # Devolvemos la humedad válida y terminamos la función
                return humidity
            # Registramos en el archivo de log (nivel WARNING) que la humedad está fuera del rango permitido (0-100%)
            logger.warning(f"Humedad inválida fuera de rango: {humidity}%")
            # Si puso 110% o -5%, avisamos y volvemos a pedir
            print("❌ Error: La humedad debe estar entre 0% y 100%.")
        # Capturamos el error si no introdujo un número
        except ValueError:
            # Registramos en el archivo de log (nivel WARNING) que el usuario no escribió un número válido en humedad
            logger.warning("Entrada no numérica en humedad.")
            # Mensaje de error claro para reintentar
            print("❌ Error: Debes ingresar un número válido (e.g., 45).")


# Definimos la función que pedirá y validará la velocidad del viento en km/h
def get_valid_wind() -> float:
    """Pide la velocidad del viento y valida que esté entre 0 y 150 km/h.
    Returns:
        float: Velocidad del viento válida introducida por el usuario.
    """
    # Bucle infinito hasta obtener un viento válido
    while True:
        # Bloque seguro contra errores de conversión
        try:
            # Capturamos entrada, limpiamos formato y convertimos a decimal
            wind = float(input("Enter wind speed (km/h): ").strip().replace(",", "."))
            # Validamos que no sea negativo ni supere el límite máximo (150 km/h)
            if 0.0 <= wind <= 150.0:
                # Entregamos el valor válido
                return wind
            # Registramos en el archivo de log (nivel WARNING) que la velocidad del viento supera el rango permitido
            logger.warning(f"Viento inválido fuera de rango: {wind} km/h")
            # Aviso si el número está fuera de rango
            print("❌ Error: La velocidad del viento debe estar entre 0 y 150 km/h.")
        # Capturamos fallo si escribió letras
        except ValueError:
            # Registramos en el archivo de log (nivel WARNING) que el usuario no escribió un número válido en viento
            logger.warning("Entrada no numérica en viento.")
            # Aviso para que vuelva a intentarlo
            print("❌ Error: Debes ingresar un número válido (e.g., 12.0).")


# Definimos la función que pedirá y validará el volumen de lluvia en milímetros
def get_valid_rain() -> float:
    """Pide el volumen de precipitación y valida que esté entre 0 y 500 mm.
    Returns:
        float: Volumen de lluvia válido introducido por el usuario.
    """
    # Bucle infinito hasta obtener un dato válido de lluvia
    while True:
        # Bloque seguro contra entradas no numéricas
        try:
            # Leemos entrada, quitamos espacios, cambiamos coma por punto y convertimos a float
            rain = float(input("Enter rainfall volume (mm): ").strip().replace(",", "."))
            # Verificamos que no sea lluvia negativa y esté dentro del tope de 500 mm
            if 0.0 <= rain <= 500.0:
                # Devolvemos el valor validado
                return rain
            # Registramos en el archivo de log (nivel WARNING) que el volumen de lluvia está fuera del rango permitido
            logger.warning(f"Lluvia inválida fuera de rango: {rain} mm")
            # Aviso si el número es negativo o mayor de 500
            print("❌ Error: La precipitación debe estar entre 0 y 500 mm.")
        # Capturamos error si escribió letras o dejó el campo vacío
        except ValueError:
            # Registramos en el archivo de log (nivel WARNING) que el usuario no escribió un número válido en lluvia
            logger.warning("Entrada no numérica en lluvia.")
            # Aviso claro para volver a pedir el dato
            print("❌ Error: Debes ingresar un número válido (e.g., 0.0).")

def is_valid_date(date_str: str) -> bool:
    """Comprueba que el texto tenga formato AAAA-MM-DD, sea una fecha real y no sea futura.
    Args:
        date_str (str): Texto a comprobar como fecha.
    Returns:
        bool: True si es una fecha válida y <= hoy, False si no lo es.
    """
    if len(date_str) != 10:
        return False
    try:
        parsed_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        return parsed_date <= date.today()
    except ValueError:
        return False


def get_valid_date() -> str:
    """Pide una fecha AAAA-MM-DD o usa la fecha actual si el usuario pulsa Enter.

    Returns:
        str: Fecha válida en formato AAAA-MM-DD.
    """
    today_str = date.today().strftime("%Y-%m-%d")

    print("\n📅 FECHA DE CAPTURA")
    print(f"   Pulsa [Enter] para hoy ({today_str}) o escribe otra fecha (AAAA-MM-DD)")

    while True:
        user_input = input("   ➤ Fecha: ").strip()

        if user_input == "":
            print(f"   ✅ Fecha seleccionada: {today_str}")
            return today_str

        if is_valid_date(user_input):
            print(f"   ✅ Fecha seleccionada: {user_input}")
            return user_input

        if len(user_input) == 10:
            try:
                if datetime.strptime(user_input, "%Y-%m-%d").date() > date.today():
                    logger.warning(f"Intento de fecha futura: '{user_input}'")
                    print(f"   ❌ No se pueden registrar fechas futuras (máximo hoy: {today_str}).")
                    print(f"   💡 Intenta de nuevo: escribe una fecha válida (AAAA-MM-DD) o pulsa [Enter] para hoy.")
                    continue
            except ValueError:
                pass

        logger.warning(f"Fecha inválida introducida por usuario: '{user_input}'")
        print(f"   ❌ '{user_input}' no es una fecha válida.")
        print(f"   💡 Intenta de nuevo: usa AAAA-MM-DD (ej. {today_str}) o pulsa [Enter] para usar la de hoy.")




