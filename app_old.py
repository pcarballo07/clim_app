# para ejecutar el código introducir en terminal: streamlit run app.py

# ==============================================================================
# 1. IMPORTACIÓN DE LIBRERÍAS Y MÓDULOS PROPIOS
# ==============================================================================
import os                                    # Para comprobar si existe logo.png en disco
import streamlit as st                       # Librería principal para la interfaz web
from datetime import date, datetime          # Para manejo de fechas y filtros de periodo

# Importamos TODOS tus módulos existentes SIN modificarlos
from store import download, save_data                 # Lectura y escritura del JSON
from validations import MADRID_STATIONS, is_duplicate # Estaciones AEMET y control de duplicados
from alerts import evaluate_alerts                    # Evaluación de alertas climáticas
from logger import logger                             # Registro centralizado de actividad (logs)
from stats import calculate_full_summary              # Nuevo módulo de cálculo estadístico (US-09)

# Ruta al archivo JSON histórico y ruta al logotipo de la barra lateral
PATH_FILE = "data/mock_real.json"
LOGO_PATH = "logo.png"  # Si lo guardas en una subcarpeta, cambia a "assets/logo.png"


# ==============================================================================
# 2. CONFIGURACIÓN DE LA PÁGINA Y CABECERA PRINCIPAL
# ==============================================================================
st.set_page_config(
    page_title="App Climática Ayuntamiento",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ App Climática Ayuntamiento")
st.caption("Departamento de Resiliencia Urbana y Smart City · Gestión Meteorológica")


# ==============================================================================
# 3. BANDA LATERAL CON LOGO (logo.png) Y MENÚ DE 3 OPCIONES
# ==============================================================================
with st.sidebar:
    # Comprobamos si existe logo.png (en la raíz o dentro de assets/) para evitar errores
    ruta_logo_real = LOGO_PATH if os.path.exists(LOGO_PATH) else "assets/logo.png"

    if os.path.exists(ruta_logo_real):
        # Usamos 3 columnas para centrar el logotipo en la banda lateral
        _, col_centro, _ = st.columns([1, 2, 1])
        with col_centro:
            st.image(ruta_logo_real, width=120)
    else:
        st.warning("⚠️ Coloca el archivo `logo.png` en la carpeta del proyecto.")

    # Título institucional debajo del logo
    st.markdown(
        """
        <div style="text-align: center;">
    <h3 style="margin: 4px 0 0 0; color: #0284c7;">ClimApp Madrid</h3>
    <p style="font-size: 14px; font-weight: 600; color: #0f172a; margin: 2px 0;">Servicio climático</p>
    <p style="font-size: 13px; color: #475569; margin: 0;">Comunidad de Madrid · Red AEMET</p>
</div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # Menú principal equivalente a las opciones 1, 2 y 3 de start_app() en main.py
    st.header("🧭 Menú Principal")
    opcion = st.radio(
        "Selecciona una acción:",
        [
            "1. Registrar nueva medición",
            "2. Consultar por zona",
            "3. Consultar estadísticas"
        ]
    )


# ==============================================================================
# 4. OPCIÓN 1: FORMULARIO DE REGISTRO DE MEDICIONES
# ==============================================================================
if opcion == "1. Registrar nueva medición":
    st.subheader("📝 Formulario de Registro")

    mock = download(PATH_FILE)
    st.info(f"📊 Estado actual: Hay **{len(mock)}** registros guardados en el histórico.")

    with st.form("formulario_registro"):
        # Selector de fecha visual con valor por defecto de hoy
        fecha_seleccionada = st.date_input("📅 Fecha de captura", value=date.today())
        date_app = fecha_seleccionada.strftime("%Y-%m-%d")

        # Desplegable con las 7 estaciones oficiales definidas en validations.py
        zone = st.selectbox(
            "📍 Selecciona la estación / zona:",
            options=list(MADRID_STATIONS.keys()),
            format_func=lambda nombre: f"{nombre} {MADRID_STATIONS[nombre]}"
        )

        # Campos numéricos en dos columnas con los mismos rangos que validations.py
        col1, col2 = st.columns(2)
        with col1:
            temperature = st.number_input(
                "🌡️ Temperatura (°C)", min_value=-20.0, max_value=50.0, value=0.0, step=10.0
            )
            wind = st.number_input(
                "💨 Viento (km/h)", min_value=0.0, max_value=150.0, value=0.0, step=10.0
            )
        with col2:
            humidity = st.number_input(
                "💧 Humedad (%)", min_value=0.0, max_value=100.0, value=0.0, step=10.0
            )
            rain = st.number_input(
                "🌧️ Lluvia (mm)", min_value=0.0, max_value=500.0, value=0.0, step=10.0
            )

        reemplazar = st.checkbox("⚠️ Reemplazar automáticamente si ya existe un registro para esta fecha y zona")
        boton_guardar = st.form_submit_button("💾 Guardar medición", type="primary")

    # Procesamiento al pulsar el botón de guardar
    if boton_guardar:
        is_update = False

        if is_duplicate(mock, date_app, zone):
            if reemplazar:
                mock = [reg for reg in mock if not (reg["fecha"] == date_app and reg["zona"] == zone)]
                is_update = True
            else:
                st.warning(
                    f"⚠️ Ya existe un registro para **{zone}** el día **{date_app}**. "
                    "Marca la casilla de reemplazo si deseas sobrescribirlo."
                )
                st.stop()

        new_register = {
            "fecha": date_app,
            "zona": zone,
            "temperatura": round(float(temperature), 1),
            "humedad": round(float(humidity), 1),
            "viento": round(float(wind), 1),
            "lluvia": round(float(rain), 1)
        }

        mock.append(new_register)
        save_data(mock, PATH_FILE)

        action = "actualizado" if is_update else "guardado"
        logger.info(
            f"Registro {action} desde web: Fecha={date_app}, Zona={zone}, "
            f"Temp={temperature}°C, Hum={humidity}%, Viento={wind} km/h, Lluvia={rain} mm"
        )

        if is_update:
            st.success(f"🔄 Registro actualizado con éxito. Total: **{len(mock)}** registros.")
        else:
            st.success(f"✅ ¡Nuevo registro guardado! Total: **{len(mock)}** registros.")

        # Evaluamos alertas climáticas usando alerts.py
        active_alerts = evaluate_alerts(new_register)
        if active_alerts:
            st.error("🚨 **ALERTAS METEOROLÓGICAS ACTIVADAS:**")
            for alert in active_alerts:
                st.warning(alert)


# ==============================================================================
# 5. OPCIÓN 2: CONSULTA POR ZONA, FILTRO DE PERIODO Y GRÁFICOS
# ==============================================================================
elif opcion == "2. Consultar por zona":
    st.subheader("🔍 Consulta por Estación / Zona")

    zone = st.selectbox(
        "📍 Elige la estación que deseas consultar:",
        options=list(MADRID_STATIONS.keys()),
        format_func=lambda nombre: f"{nombre}  {MADRID_STATIONS[nombre]}"
    )

    mock = download(PATH_FILE)
    zone_records = sorted(
        [record for record in mock if record["zona"].lower() == zone.lower()],
        key=lambda r: r["fecha"]
    )

    if zone_records:
        fecha_min = datetime.strptime(zone_records[0]["fecha"], "%Y-%m-%d").date()
        fecha_max = datetime.strptime(zone_records[-1]["fecha"], "%Y-%m-%d").date()

        # Filtro de periodo con fecha de inicio y fin
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            fecha_inicio = st.date_input("📅 Fecha de inicio (Primer registro):", value=fecha_min, min_value=fecha_min, max_value=fecha_max)
        with f_col2:
            fecha_fin = st.date_input("📅 Fecha de fin (Último registro):", value=fecha_max, min_value=fecha_min, max_value=fecha_max)

        if fecha_inicio > fecha_fin:
            st.error("❌ La fecha de inicio no puede ser posterior a la fecha de fin.")
            st.stop()

        inicio_str = fecha_inicio.strftime("%Y-%m-%d")
        fin_str = fecha_fin.strftime("%Y-%m-%d")

        filtered_records = [r for r in zone_records if inicio_str <= r["fecha"] <= fin_str]

        logger.info(
            f"Consulta web para '{zone}' ({inicio_str} a {fin_str}): "
            f"{len(filtered_records)} registros encontrados."
        )

        if filtered_records:
            st.success(f"📂 Se encontraron **{len(filtered_records)}** registros para **{zone}**:")
            st.dataframe(filtered_records, use_container_width=True)

            # Tarjetas del último registro del periodo
            ultimo = filtered_records[-1]
            st.markdown(f"#### 📌 Última medición del periodo (`{ultimo['fecha']}`)")
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Temperatura", f"{ultimo['temperatura']} °C")
            m2.metric("Humedad", f"{ultimo['humedad']} %")
            m3.metric("Viento", f"{ultimo['viento']} km/h")
            m4.metric("Lluvia", f"{ultimo['lluvia']} mm")

            st.divider()

            # Gráficos individuales por indicador
            st.markdown(f"#### 📈 Evolución de indicadores en {zone}")
            g_col1, g_col2 = st.columns(2)
            with g_col1:
                st.markdown("**🌡️ Temperatura (°C)**")
                st.line_chart(filtered_records, x="fecha", y="temperatura", color="#ef4444")
            with g_col2:
                st.markdown("**💧 Humedad Relativa (%)**")
                st.line_chart(filtered_records, x="fecha", y="humedad", color="#0284c7")

            g_col3, g_col4 = st.columns(2)
            with g_col3:
                st.markdown("**💨 Velocidad del Viento (km/h)**")
                st.line_chart(filtered_records, x="fecha", y="viento", color="#0d9488")
            with g_col4:
                st.markdown("**🌧️ Precipitación / Lluvia (mm)**")
                st.bar_chart(filtered_records, x="fecha", y="lluvia", color="#3b82f6")
        else:
            st.warning(f"⚠️ No hay registros para **{zone}** entre `{inicio_str}` y `{fin_str}`.")
    else:
        st.info(f"ℹ️ No hay registros guardados todavía para **{zone}**.")


# ==============================================================================
# 6. OPCIÓN 3: ESTADÍSTICAS CLIMÁTICAS (Conectado a stats.py)
# ==============================================================================
elif opcion == "3. Consultar estadísticas":
    st.subheader("📊 Estadísticas Climáticas")

    mock = download(PATH_FILE)

    if not mock:
        st.info("ℹ️ No hay registros guardados todavía para calcular estadísticas.")
        st.stop()

    # Selector de alcance equivalente a sub_option 1 y 2 en main.py
    alcance = st.radio(
        "Elige el alcance del análisis:",
        ["Estadísticas globales (todas las estaciones)", "Estadísticas por estación / zona"],
        horizontal=True
    )

    if alcance == "Estadísticas globales (todas las estaciones)":
        registros_analizar = mock
        titulo_resumen = "Todas las estaciones (Global)"
        logger.info(f"Estadísticas globales consultadas desde web ({len(mock)} registros).")
    else:
        zone = st.selectbox(
            "📍 Selecciona la estación:",
            options=list(MADRID_STATIONS.keys()),
            format_func=lambda nombre: f"{nombre} (AEMET: {MADRID_STATIONS[nombre]})"
        )
        registros_analizar = [r for r in mock if r["zona"].lower() == zone.lower()]
        titulo_resumen = f"Zona {zone}"
        logger.info(f"Estadísticas web consultadas para '{zone}' ({len(registros_analizar)} registros).")

    # Llamamos directamente a la función calculate_full_summary() de tu módulo stats.py
    summary = calculate_full_summary(registros_analizar)

    if summary:
        total_reg = summary["temperatura"]["total_records"]
        st.success(f"📈 Resumen estadístico: **{titulo_resumen}** (**{total_reg}** registros analizados)")

        # Configuración visual de cada indicador para pintarlo en tarjetas ordenadas
        config_indicadores = [
            ("temperatura", "🌡️ Temperatura", "°C"),
            ("humedad", "💧 Humedad Relativa", "%"),
            ("viento", "💨 Velocidad del Viento", "km/h"),
            ("lluvia", "🌧️ Precipitación / Lluvia", "mm"),
        ]

        # Recorremos los 4 indicadores calculados por stats.py y mostramos Media, Mínimo y Máximo
        for clave, titulo, unidad in config_indicadores:
            metricas = summary[clave]
            st.markdown(f"##### {titulo}")
            c1, c2, c3 = st.columns(3)
            c1.metric("Media (Avg)", f"{metricas['avg']} {unidad}")
            c2.metric("Mínimo (Min)", f"{metricas['min']} {unidad}")
            c3.metric("Máximo (Max)", f"{metricas['max']} {unidad}")
            st.divider()
    else:
        st.warning("⚠️ No hay registros disponibles para la selección actual.")