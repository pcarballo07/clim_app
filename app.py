# Para ejecutar: streamlit run app.py

# ==============================================================================
# 1. IMPORTACIÓN DE LIBRERÍAS Y MÓDULOS PROPIOS
# ==============================================================================
import os
import urllib.parse
import streamlit as st
from datetime import date, datetime

from store import download, save_data
from validations import MADRID_STATIONS, is_duplicate
from alerts import evaluate_alerts
from logger import logger
from stats import calculate_full_summary

PATH_FILE = "data/mock_real.json"
LOGO_PATH = "logo.png"
CSS_PATH = "assets/styles.css"


# ==============================================================================
# 2. CONFIGURACIÓN DE PÁGINA Y CARGA DE ESTILOS EXTERNOS
# ==============================================================================
if "sidebar_state" not in st.session_state:
    st.session_state["sidebar_state"] = "auto"

st.set_page_config(
    page_title="ClimApp Madrid · Servicio Climático",
    page_icon="🌤️",
    layout="centered",
    initial_sidebar_state=st.session_state["sidebar_state"]
)

st.set_page_config(
    page_title="ClimApp Madrid · Servicio Climático",
    page_icon="🌤️",
    layout="centered",
    initial_sidebar_state="auto"
)


def load_css(file_path: str) -> None:
    """Carga la hoja de estilos externa si existe en disco."""
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css(CSS_PATH)

def actualizar_fondo_vectorial_madrid(registros: list, modo_manual: str = "Automático") -> None:
    """Genera fondos vectoriales SVG de Madrid (Soleado, Lluvioso, Frío, Viento) 100% offline."""
    estado = "soleado"

    if modo_manual != "Automático":
        mapa_manual = {
            "☀️ Soleado": "soleado",
            "🌧️ Lluvioso": "lluvioso",
            "❄️ Frío": "frio",
            "💨 Viento": "viento",
        }
        estado = mapa_manual.get(modo_manual, "soleado")
    elif "last_weather_record" in st.session_state or registros:
     if "last_weather_record" in st.session_state:
         ultimo = st.session_state["last_weather_record"]
     else:
         fecha_reciente = max(r["fecha"] for r in registros)
         ultimo = [r for r in registros if r["fecha"] == fecha_reciente][-1]

     if ultimo.get("lluvia", 0) > 0.5:
         estado = "lluvioso"
     elif ultimo.get("viento", 0) >= 35:
         estado = "viento"
     elif ultimo.get("temperatura", 15) <= 8:
         estado = "frio"


    # Silueta vectorial del Skyline de Madrid (Cuatro Torres + Puerta de Alcalá + Faro)
    skyline_madrid = (
        '<g fill="#10375C" fill-opacity="0.22">'
        '<rect x="120" y="130" width="28" height="190" rx="2"/>'
        '<polygon points="160,115 188,125 188,320 160,320"/>'
        '<rect x="200" y="140" width="26" height="180" rx="2"/>'
        '<rect x="238" y="155" width="30" height="165" rx="2"/>'
        '<rect x="310" y="210" width="55" height="110"/>'
        '<circle cx="337" cy="210" r="22"/>'
        '<rect x="380" y="230" width="70" height="90"/>'
        '<rect x="520" y="245" width="140" height="75"/>'
        '<rect x="535" y="230" width="110" height="15"/>'
        '<rect x="565" y="215" width="50" height="15"/>'
        '<path d="M542,320 V275 A10,10 0 0,1 562,275 V320 Z" fill="#F4F7FA"/>'
        '<path d="M580,320 V270 A10,10 0 0,1 600,270 V320 Z" fill="#F4F7FA"/>'
        '<path d="M618,320 V275 A10,10 0 0,1 638,275 V320 Z" fill="#F4F7FA"/>'
        '<rect x="760" y="165" width="8" height="155"/>'
        '<ellipse cx="764" cy="185" rx="22" ry="6"/>'
        '<rect x="0" y="315" width="1000" height="25"/>'
        '</g>'
    )

    detalles_clima = {
        "soleado": {
            "gradiente": "linear-gradient(160deg, #EBF5FB 0%, #F4F7FA 55%, #FEF5E7 100%)",
            "vector_extra": (
                '<circle cx="840" cy="75" r="45" fill="#F5B014" fill-opacity="0.28"/>'
                '<circle cx="840" cy="75" r="65" fill="none" stroke="#F5B014" stroke-width="3" stroke-dasharray="10 12" stroke-opacity="0.30"/>'
            ),
        },
        "lluvioso": {
            "gradiente": "linear-gradient(160deg, #9CC3E4 0%, #CBDCEB 50%, #E2E8F0 100%)",
            "vector_extra": (
                '<g stroke="#2B8AC6" stroke-width="3" stroke-linecap="round" stroke-opacity="0.35">'
                '<line x1="150" y1="40" x2="135" y2="85"/>'
                '<line x1="290" y1="30" x2="275" y2="75"/>'
                '<line x1="450" y1="50" x2="435" y2="95"/>'
                '<line x1="620" y1="25" x2="605" y2="70"/>'
                '<line x1="790" y1="45" x2="775" y2="90"/>'
                '<line x1="880" y1="60" x2="865" y2="105"/>'
                '</g>'
            ),
        },
        "frio": {
            "gradiente": "linear-gradient(160deg, #CBE4F9 0%, #EBF5FB 50%, #FFFFFF 100%)",
            "vector_extra": (
                '<polygon points="0,315 180,185 360,315" fill="#2B8AC6" fill-opacity="0.14"/>'
                '<polygon points="240,315 460,165 680,315" fill="#10375C" fill-opacity="0.10"/>'
                '<g fill="#2B8AC6" fill-opacity="0.35">'
                '<circle cx="210" cy="70" r="5"/><circle cx="380" cy="95" r="6"/>'
                '<circle cx="550" cy="60" r="5"/><circle cx="720" cy="85" r="6"/>'
                '<circle cx="860" cy="55" r="5"/>'
                '</g>'
            ),
        },
        "viento": {
            "gradiente": "linear-gradient(135deg, #C7EDE6 0%, #E2E8F0 50%, #D6EAF8 100%)",
            "vector_extra": (
                '<g fill="none" stroke="#2B8AC6" stroke-width="3.5" stroke-linecap="round" stroke-opacity="0.32">'
                '<path d="M90,70 Q210,50 330,70 T550,65"/>'
                '<path d="M260,105 Q400,85 540,105 T780,100"/>'
                '<path d="M480,45 Q620,25 760,45 T940,40"/>'
                '</g>'
            ),
        },
    }

    config = detalles_clima.get(estado, detalles_clima["soleado"])
    ns = "http" + "://" + "www." + "w3.org/2000/svg"
    svg_completo = (
        f'<svg xmlns="{ns}" viewBox="0 0 1000 340" preserveAspectRatio="xMidYMax slice">'
        f"{config['vector_extra']}{skyline_madrid}</svg>"
    )
    svg_codificado = urllib.parse.quote(svg_completo, safe="")

    st.markdown(
        f"""
        <style>
        html body .stApp {{
            background-image: url("data:image/svg+xml,{svg_codificado}"), {config['gradiente']} !important;
            background-position: bottom center, center center !important;
            background-repeat: no-repeat, no-repeat !important;
            background-size: 100% auto, cover !important;
            background-attachment: fixed !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# Cabecera simétrica principal
st.markdown(
    """
    <div class="main-header">
        <h1 class="main-title">ClimApp Madrid</h1>
        <p class="main-subtitle">Servicio Climático</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ==============================================================================
# 3. BANDA LATERAL CON LOGO CENTRADO Y BOTONES UNIFORMES
# ==============================================================================
if "menu_opcion" not in st.session_state:
    st.session_state["menu_opcion"] = "📝 Registrar medición"

with st.sidebar:
    ruta_logo_real = LOGO_PATH if os.path.exists(LOGO_PATH) else "assets/logo.png"

    if os.path.exists(ruta_logo_real):
        # Centrado garantizado mediante columnas de Streamlit
        _, col_logo, _ = st.columns([1, 2, 1])
        with col_logo:
            st.image(ruta_logo_real, use_container_width=True)
    else:
        st.warning("⚠️ Coloca el archivo `logo.png` en la raíz o en `assets/`.")

    st.markdown(
        """
        <div class="sidebar-brand">
            <h3>ClimApp Madrid</h3>
            <p class="brand-sub">Servicio Climático</p>
            <p class="brand-org">Comunidad de Madrid · Red AEMET</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    opciones_menu = [
        "📝 Registrar medición",
        "🔍 Consultar por zona",
        "📊 Estadísticas"
    ]


    # Botones nativos de ancho completo (100% uniformes en tamaño)
    for item in opciones_menu:
        es_activo = (st.session_state["menu_opcion"] == item)
        if st.button(
            item,
            key=f"nav_{item}",
            use_container_width=True,
            type="secondary" if es_activo else "secondary"
        ):
            st.session_state["menu_opcion"] = item
            st.session_state["sidebar_state"] = "collapsed"
            st.rerun()

    st.divider()
    escenario_demo = st.selectbox(
        "🎨 Fondo climático",
        options=["Automático", "☀️ Soleado", "🌧️ Lluvioso", "❄️ Frío", "💨 Viento"],
        index=0,
    )

# Activa el fondo vectorial dinámico según el JSON o la selección de demo
actualizar_fondo_vectorial_madrid(download(PATH_FILE), escenario_demo)

opcion = st.session_state["menu_opcion"]

# ==============================================================================
# 4. OPCIÓN 1: FORMULARIO DE REGISTRO (CAMPOS OBLIGATORIOS Y REEMPLAZO LIMPIO)
# ==============================================================================
if opcion == "📝 Registrar medición":
    st.subheader("📝 Formulario de Registro")

    mock = download(PATH_FILE)
    st.info(f"📊 Estado actual: Hay **{len(mock)}** registros guardados en el histórico.")

    

    with st.form("formulario_registro", clear_on_submit=True):
        fecha_seleccionada = st.date_input(
            "📅 Fecha de captura",
            value=date.today(),
            max_value=date.today()
        )
        date_app = fecha_seleccionada.strftime("%Y-%m-%d")

        zone = st.selectbox(
            "📍 Estación / Zona:",
            options=list(MADRID_STATIONS.keys()),
            index=None,
            placeholder="Selecciona una estación de Madrid...",
            format_func=lambda nombre: f"{nombre} ({MADRID_STATIONS[nombre]})"
        )

        # value=None deja los campos vacíos y obliga al usuario a introducir cada medición
        col1, col2 = st.columns(2)
        with col1:
            temperature = st.number_input(
                "🌡️ Temperatura (°C)", min_value=-20.0, max_value=50.0, value=None, step=0.5, placeholder="Ej. 22.5"
            )
            wind = st.number_input(
                "💨 Viento (km/h)", min_value=0.0, max_value=150.0, value=None, step=1.0, placeholder="Ej. 15.0"
            )
        with col2:
            humidity = st.number_input(
                "💧 Humedad (%)", min_value=0.0, max_value=100.0, value=None, step=1.0, placeholder="Ej. 45.0"
            )
            rain = st.number_input(
                "🌧️ Lluvia (mm)", min_value=0.0, max_value=500.0, value=None, step=0.5, placeholder="Ej. 0.0"
            )

        boton_guardar = st.form_submit_button("💾 Guardar medición", type="secondary")

    # Procesamiento al pulsar guardar
    if boton_guardar:
        # Validamos que ningún campo esté vacío (incluyendo el 0.0 que sí es válido si el usuario lo escribe)
        if not zone:
            st.error("❌ Debes seleccionar una estación antes de guardar.")
            st.stop()
        if any(val is None for val in [temperature, humidity, wind, rain]):
            st.error("❌ Debes rellenar todas las mediciones (Temperatura, Humedad, Viento y Lluvia) antes de guardar.")
            st.stop()

        new_register = {
            "fecha": date_app,
            "zona": zone,
            "temperatura": round(float(temperature), 1),
            "humedad": round(float(humidity), 1),
            "viento": round(float(wind), 1),
            "lluvia": round(float(rain), 1)
        }

        if is_duplicate(mock, date_app, zone):
            st.session_state["pending_duplicate"] = new_register
            st.rerun()
        else:
            st.session_state.pop("pending_duplicate", None)
            mock.append(new_register)
            save_data(mock, PATH_FILE)

            logger.info(
                f"Registro guardado desde web: Fecha={date_app}, Zona={zone}, "
                f"Temp={new_register['temperatura']}°C, Hum={new_register['humedad']}%, "
                f"Viento={new_register['viento']} km/h, Lluvia={new_register['lluvia']} mm"
            )
            st.session_state["feedback_success"] = f"✅ ¡Nuevo registro guardado! Total: **{len(mock)}** registros."
            st.session_state["last_saved_record"] = new_register
            st.session_state["last_weather_record"] = new_register
            active_alerts = evaluate_alerts(new_register)
            if active_alerts:
                st.session_state["feedback_alerts"] = active_alerts
            st.rerun()

    # Confirmación dinámica SOLO si el registro estaba duplicado
    if "pending_duplicate" in st.session_state:
        pendiente = st.session_state["pending_duplicate"]
        st.warning(
            f"⚠️ Ya existe un registro para **{pendiente['zona']}** el día **{pendiente['fecha']}**. "
            "¿Deseas reemplazarlo con los nuevos datos?"
        )
        c_confirm, c_cancel = st.columns(2)
        with c_confirm:
            if st.button("🔄 Sí, reemplazar", type="primary"):
                mock = [
                    reg for reg in mock
                    if not (reg["fecha"] == pendiente["fecha"] and reg["zona"].lower() == pendiente["zona"].lower())
                ]
                mock.append(pendiente)
                save_data(mock, PATH_FILE)

                logger.info(
                    f"Registro actualizado desde web: Fecha={pendiente['fecha']}, Zona={pendiente['zona']}, "
                    f"Temp={pendiente['temperatura']}°C, Hum={pendiente['humedad']}%, "
                    f"Viento={pendiente['viento']} km/h, Lluvia={pendiente['lluvia']} mm"
                )
                st.session_state["feedback_success"] = f"🔄 Registro actualizado con éxito. Total: **{len(mock)}** registros."
                st.session_state["last_saved_record"] = pendiente
                st.session_state["last_weather_record"] = pendiente
                active_alerts = evaluate_alerts(pendiente)
                if active_alerts:
                    st.session_state["feedback_alerts"] = active_alerts

                del st.session_state["pending_duplicate"]
                st.rerun()

        with c_cancel:
            if st.button("❌ Cancelar"):
                del st.session_state["pending_duplicate"]
                st.session_state["feedback_info"] = "🚫 Operación cancelada. Se conservó el registro anterior."
                st.rerun()
    # Mostramos mensajes pendientes tras recargar la interfaz (ej. tras reemplazar o cancelar)
    if "feedback_success" in st.session_state:
        st.success(st.session_state.pop("feedback_success"))
        if "last_saved_record" in st.session_state:
            st.dataframe([st.session_state.pop("last_saved_record")], use_container_width=True, hide_index=True)
    if "feedback_info" in st.session_state:
        st.info(st.session_state.pop("feedback_info"))
    if "feedback_alerts" in st.session_state:
        st.error("🚨 **ALERTAS METEOROLÓGICAS ACTIVADAS:**")
        for alert in st.session_state.pop("feedback_alerts"):
            st.warning(alert)



# ==============================================================================
# 5. OPCIÓN 2: CONSULTA POR ZONA (SIN ZONA INICIAL, FECHA HOY Y TOTAL GLOBAL)
# ==============================================================================
elif opcion == "🔍 Consultar por zona":
    st.subheader("🔍 Consulta por Estación / Zona")

    mock = download(PATH_FILE)
    st.info(f"🌐 Total de registros globales en la base de datos: **{len(mock)}**")

    zone = st.selectbox(
        "📍 Elige la estación que deseas consultar:",
        options=list(MADRID_STATIONS.keys()),
        index=None,
        placeholder="Selecciona una estación para filtrar...",
        format_func=lambda nombre: f"{nombre} ({MADRID_STATIONS[nombre]})"
    )

    if not zone:
        st.date_input("📅 Fecha actual:", value=date.today(), disabled=True)
        st.caption("👆 Elige una estación en el selector superior para ver su histórico y gráficas.")
        st.stop()

    zone_records = sorted(
        [record for record in mock if record["zona"].lower() == zone.lower()],
        key=lambda r: r["fecha"],
        reverse=True
    )

    if zone_records:
        fecha_min = datetime.strptime(zone_records[-1]["fecha"], "%Y-%m-%d").date()
        fecha_max = datetime.strptime(zone_records[0]["fecha"], "%Y-%m-%d").date()

        f_col1, f_col2 = st.columns(2)
        with f_col1:
            fecha_inicio = st.date_input("📅 Fecha de inicio:", value=fecha_min, min_value=fecha_min, max_value=fecha_max)
        with f_col2:
            fecha_fin = st.date_input("📅 Fecha de fin:", value=fecha_max, min_value=fecha_min, max_value=fecha_max)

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

            ultimo = filtered_records[-1]
            st.markdown(f"#### 📌 Última medición del periodo (`{ultimo['fecha']}`)")
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Temperatura", f"{ultimo['temperatura']} °C")
            m2.metric("Humedad", f"{ultimo['humedad']} %")
            m3.metric("Viento", f"{ultimo['viento']} km/h")
            m4.metric("Lluvia", f"{ultimo['lluvia']} mm")

            st.divider()

            # Gráficos guiados por los colores del logo (#B81D24 rojo, #2B8AC6 azul cielo, #388E3C verde, #10375C marino)
            st.markdown(f"#### 📈 Evolución de indicadores en {zone}")
            g_col1, g_col2 = st.columns(2)
            with g_col1:
                st.markdown("**🌡️ Temperatura (°C)**")
                st.line_chart(filtered_records, x="fecha", y="temperatura", color="#B81D24")
            with g_col2:
                st.markdown("**💧 Humedad Relativa (%)**")
                st.line_chart(filtered_records, x="fecha", y="humedad", color="#2B8AC6")

            g_col3, g_col4 = st.columns(2)
            with g_col3:
                st.markdown("**💨 Velocidad del Viento (km/h)**")
                st.line_chart(filtered_records, x="fecha", y="viento", color="#388E3C")
            with g_col4:
                st.markdown("**🌧️ Precipitación / Lluvia (mm)**")
                st.bar_chart(filtered_records, x="fecha", y="lluvia", color="#10375C")
        else:
            st.warning(f"⚠️ No hay registros para **{zone}** entre `{inicio_str}` y `{fin_str}`.")
    else:
        st.info(f"ℹ️ No hay registros guardados todavía para **{zone}**.")


# ==============================================================================
# 6. OPCIÓN 3: ESTADÍSTICAS CLIMÁTICAS (BOTONES MODERNOS DE ALCANCE)
# ==============================================================================
elif opcion == "📊 Estadísticas":
    st.subheader("📊 Estadísticas Climáticas")

    mock = download(PATH_FILE)

    if not mock:
        st.info("ℹ️ No hay registros guardados todavía para calcular estadísticas.")
        st.stop()

    opciones_alcance = ["🌍 Global (Todas las estaciones)", "📍 Por estación / zona"]
    if hasattr(st, "segmented_control"):
        alcance = st.segmented_control(
            "Elige el alcance del análisis:",
            options=opciones_alcance,
            default=opciones_alcance[0]
        )
    else:
        alcance = st.radio("Elige el alcance del análisis:", opciones_alcance, horizontal=True)

    if alcance == opciones_alcance[0] or alcance is None:
        registros_analizar = mock
        titulo_resumen = "Todas las estaciones (Global)"
        logger.info(f"Estadísticas globales consultadas desde web ({len(mock)} registros).")
    else:
        zone = st.selectbox(
            "📍 Selecciona la estación:",
            options=list(MADRID_STATIONS.keys()),
            index=None,
            placeholder="Elige una estación...",
            format_func=lambda nombre: f"{nombre} (AEMET: {MADRID_STATIONS[nombre]})"
        )
        if not zone:
            st.stop()
        registros_analizar = [r for r in mock if r["zona"].lower() == zone.lower()]
        titulo_resumen = f"Zona {zone}"
        logger.info(f"Estadísticas web consultadas para '{zone}' ({len(registros_analizar)} registros).")

    summary = calculate_full_summary(registros_analizar)

    if summary:
        total_reg = summary["temperatura"]["total_records"]
        st.success(f"📈 Resumen estadístico: **{titulo_resumen}** (**{total_reg}** registros analizados)")

        config_indicadores = [
            ("temperatura", "🌡️ Temperatura", "°C"),
            ("humedad", "💧 Humedad Relativa", "%"),
            ("viento", "💨 Velocidad del Viento", "km/h"),
            ("lluvia", "🌧️ Precipitación / Lluvia", "mm"),
        ]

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
