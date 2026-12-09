# ClimApp Madrid · Sistema de Monitorización Climática de Resiliencia Urbana

> **Proyecto I — Módulo I**: Aplicación de consola en Python para la digitalización, validación, alerta temprana y análisis histórico de datos meteorológicos urbanos del Ayuntamiento de Madrid.  
> **Cliente / Entidad:** Departamento de Resiliencia Urbana y Smart City — Ayuntamiento de Madrid.  
> **Integración de Datos:** Conexión e ingesta automatizada mediante la API de AEMET OpenData para la generación del dataset histórico inicial (*mock real*).

---

## 📋 Resumen del Proyecto

**ClimApp Madrid** es una solución informática modular proyectada para digitalizar, automatizar y auditar el registro y análisis de datos meteorológicos en los parques, huertos urbanos y estaciones manuales del Ayuntamiento de Madrid.

El núcleo de la solución es su **aplicación base ejecutable por terminal (`main.py`)**, concebida como el Producto Mínimo Viable (MVP) para operarios y técnicos municipales. Se complementa con una **interfaz gráfica web en Streamlit (`app.py`)**, un motor de **validación de rangos lógicos**, un evaluador de **alertas meteorológicas de riesgo**, módulo de **estadísticas climatológicas**, capa de **persistencia en JSON**, trazabilidad completa en **logs** y una suite de **pruebas unitarias automatizadas (`pytest`)**.

---

## 🔗 Recursos y Enlaces del Proyecto

| Recurso | Enlace directo | Descripción |
| :--- | :--- | :--- |
| 📊 **Presentación (PPTX)** | [Ver presentación](https://drive.google.com/file/d/1mkit5X6a5Al0n-xC9-Ol_TLKrLfCUMeW/view?usp=sharing) | Diapositivas ejecutivas de la exposición ante el Ayuntamiento. |
| 🎬 **Vídeo Demo** | [Ver demo en vídeo](https://drive.google.com/file/d/1GPS8TTs2eJHOhs4n4ZkE1N1MG6GukL1L/view?usp=sharing) | Demostración funcional en consola (`main.py`) e interfaz Streamlit. |
| 📋 **Tablero Trello** | [Ir a Trello (Equipo 4)](https://trello.com/invite/b/6b044cd6804304d8c58b3b7a/ATTI3be2d3fe3304fe0e8914eae5b0561fe4BE801BFE/climapp) | Seguimiento Kanban, Sprints y *Definition of Done*. |
| 📱 **Acceso rápido (QR)** | <img src="assets/qr_climapp.png" width="120" alt="QR ClimApp"> | Escanea para acceder directamente al repositorio / demo. |

---

## 🏛️ Arquitectura Modular y Estructura del Repositorio

El proyecto sigue una arquitectura limpia desacoplada respetando la separación de responsabilidades:

```text
clim_app/
├── .streamlit/
│   └── config.toml          # Configuración visual de Streamlit (tema claro y colores oficiales)
├── assets/
│   ├── logo.png             # Logotipo oficial de ClimApp Madrid
│   └── styles.css           # Hoja de estilos personalizada (paleta institucional y responsive)
├── data/
│   └── mock_real.json       # Dataset de mediciones alimentado vía API AEMET OpenData
├── logs/
│   └── app.log              # Archivo de auditoría y registro de eventos del sistema
├── tests/
│   └── test_app.py          # Suite de pruebas unitarias automatizadas con Pytest
├── utils/
│   ├── basicos_git.md       # Guía rápida de comandos y flujo de trabajo Git
│   └── descargar_aemet.py   # Ingesta e integración de datos desde la API AEMET OpenData
├── main.py                  # Aplicación principal de consola (MVP con interfaz interactiva en terminal)
├── app.py                   # Interfaz gráfica web interactiva (Dashboard visual con Streamlit)
├── validations.py           # Lógica de validación de entradas, rangos físicos, fechas y duplicados
├── alerts.py                # Motor de evaluación de reglas de alertas tempranas
├── stats.py                 # Cálculo de métricas estadísticas (medias, mínimos, máximos)
├── store.py                 # Módulo I/O para persistencia atómica y lectura segura en JSON
├── logger.py                # Sistema centralizado de registro de eventos y trazabilidad (logs)
├── requirements.txt         # Lista de dependencias del proyecto (pytest, streamlit, python-dotenv)
├── .gitignore               # Configuración de exclusiones de Git (venv, .env, logs, __pycache__)
├── README.md                # Documentación principal e instrucciones de instalación y uso
├── dailies.md               # Bitácora metodológica Scrum (Daily meetings, roles y Sprints)
└── retrospectives.md        # Retrospectivas de cierre de Sprint y mejoras continuas


```

---

## 🌐 Ingesta de Datos y Generación del Mock desde API AEMET

Para asegurar que la aplicación trabaje con datos reales sin depender de un archivo inicial vacío:

1. **Conexión API AEMET OpenData (`descargar_aemet.py`)**: Se realizan peticiones HTTP a los endpoints oficiales de AEMET OpenData para extraer series climatológicas reales de las estaciones de la Comunidad de Madrid.
2. **Transformación y Normalización**: Los campos recibidos de AEMET se parsean y adaptan a las claves estandarizadas del sistema municipal (`fecha`, `zona`, `temperatura`, `humedad`, `viento`, `lluvia`).
3. **Persistencia del Mock (`data/mock_real.json`)**: El dataset procesado se almacena como archivo JSON local. La aplicación base (`main.py`) lee y actualiza este histórico sin sobrescribirlo ni perder información previa.

---

## 🖥️ Funcionalidades de la Aplicación Base de Consola (`main.py`)

La interfaz de terminal opera mediante un menú interactivo continuo diseñado para operarios de campo:

1. **Registrar Nueva Medición**:
   - **Fecha asistida**: Muestra la fecha del día (`date.today()`) por defecto (con opción de pulsar `Enter`) o permite introducir una personalizada (`AAAA-MM-DD`).
   - **Selección de Estación**: Menú interactivo con el catálogo oficial de estaciones de Madrid (`MADRID_STATIONS`: Centro, Barajas, Getafe, Alcalá de Henares, Aranjuez, Colmenar Viejo, Navacerrada).
   - **Control de Duplicados**: Si existe una lectura previa para la misma fecha y zona, solicita confirmación explícita (`s/n`) para reemplazarla o mantener la existente.
   - **Entrada Validada**: Fuerza el ingreso de datos dentro de rangos físicos reales.
2. **Consultar por Zona Geográfica**:
   - Muestra el historial completo de lecturas registradas para una estación seleccionada.
3. **Consultar Estadísticas Climatológicas**:
   - Calcula y despliega promedios, valores mínimos y máximos para temperatura, humedad, viento y lluvia, tanto a nivel **Global** como **Filtrado por estación**.
4. **Salir**:
   - Finalización limpia con registro en log.

---

## 🛡️ Validaciones de Rango y Sistema de Alertas

### 1. Rangos de Validación Física (`validations.py`)

Cualquier valor fuera de rango es rechazado solicitando reintento inmediato al usuario:

| Indicador Meteorológico | Unidad | Rango Mínimo | Rango Máximo | Regla de Validación |
| :--- | :---: | :---: | :---: | :--- |
| **Fecha** | `AAAA-MM-DD` | — | — | Formato ISO estricto (`datetime.strptime`). |
| **Temperatura** | °C | `-20.0` | `50.0` | Previene lecturas erróneas por transcripción. |
| **Humedad Relativa** | % | `0.0` | `100.0` | Evita valores negativos o superiores al 100%. |
| **Velocidad Viento** | km/h | `0.0` | `150.0` | Control de límites físicos reales. |
| **Precipitación / Lluvia** | mm | `0.0` | `500.0` | Acumulado diario de lluvia. |

### 2. Motor de Alertas Tempranas (`alerts.py`)

Evalúa los registros e imprime avisos en pantalla guardándolos con nivel `WARNING` en `logs/clim_app.log`:

- 🔴 **Alerta Roja por Calor Extremo**: Temperatura $\ge 40.0^\circ\text{C}$
- 🟠 **Alerta Naranja por Calor**: Temperatura $\ge 35.0^\circ\text{C}$
- 🔵 **Alerta por Frío Extremo**: Temperatura $\le 0.0^\circ\text{C}$
- 💨 **Alerta por Viento Fuerte**: Viento $\ge 70.0\text{ km/h}$
- 🌧️ **Alerta por Lluvia Intensa**: Precipitación $\ge 30.0\text{ mm}$
- 💧 **Alerta por Humedad Extrema / Baja**: Humedad $\ge 90.0\%$ o $\le 20.0\%$

---

## 🧪 Suite de Pruebas Unitarias Automatizadas (`test_app.py`)

El proyecto incorpora pruebas automáticas ejecutables mediante `pytest` que verifican los módulos fundamentales:

1. **`test_humidity_validation`**: Simula entradas de humedad fuera de rango (ej. 110%) comprobando que se rechacen y valida la aceptación de lecturas correctas (55%).
2. **`test_date_validation`**: Comprueba la validación estricta del formato `AAAA-MM-DD` y la detección de fechas inexistentes o mal formateadas.
3. **`test_evaluate_alerts`**: Simula registros con condiciones meteorológicas extremas y verifica la correcta activación simultánea de las alertas correspondientes.

Para ejecutar la suite de pruebas:
```bash
pytest test_app.py -v
```

---

## 🔄 Metodología de Trabajo y Marco Scrum (`dailies.md`)

El desarrollo ha seguido la metodología **Scrum** mediante sesiones de trabajo colaborativo en **Mob Programming**:

* **Roles Asignados**:
  * **Product Owner (PO)**: Pablo
  * **Scrum Master (SM)**: Nayibeth
  * **Equipo de Desarrollo**: 6 miembros en programación conjunta.
* **Ciclos de Trabajo (Sprints)**:
  * **Sprint 0**: Planificación de arquitectura, creación del entorno virtual (`venv`), configuración de `.gitignore` y definición de la *Definition of Done* (DoD).
  * **Sprint 1**: Ingesta API AEMET, capa de persistencia JSON (`store.py`), validaciones (`validations.py`) y desarrollo del MVP en consola (`main.py`).
  * **Sprint 2**: Implementación de alertas (`alerts.py`), módulo de estadísticas (`stats.py`), logging (`logger.py`), suite de tests (`test_app.py`), dashboard en Streamlit (`app.py`) y documentación final.
* **Seguimiento Metodológico**:
  * Registro de reuniones diarias en `dailies.md`.
  * Mantenimiento diario del tablero Kanban y actualización manual del gráfico **Burndown** por parte de la SM.

---

## 📊 Matriz de Cumplimiento de Requisitos (`Proyecto_I_Módulo_I.pdf`)

| Requisito del Proyecto PDF | Estado | Evidencia e Implementación |
| :--- | :---: | :--- |
| **Aplicación Base de Consola (MVP)** | Cumplido | Menú interactivo en terminal implementado en `main.py`. |
| **Digitalización de Mediciones** | Cumplido | Formulario asistido para captura manual en parques y viveros. |
| **Validación Estricta de Datos** | Cumplido | Control de rangos numéricos y manejo de `ValueError` en `validations.py`. |
| **Control de Duplicados (Fecha + Zona)** | Cumplido | Función `is_duplicate()` con confirmación interactiva `s/n`. |
| **Persistencia JSON sin Pérdida** | Cumplido | Escritura y lectura atómica sobre `data/mock_real.json` en `store.py`. |
| **Generación de Mock desde API AEMET** | Cumplido | Script `descargar_aemet.py` conectado a la API de AEMET OpenData. |
| **Sistema de Alertas Automáticas** | Cumplido | Módulo `alerts.py` con umbrales de riesgo meteorológico. |
| **Consultas por Estación / Zona** | Cumplido | Filtrado de historial por estación en `main.py`. |
| **Cálculo de Estadísticas Climatológicas** | Cumplido | Módulo `stats.py` con medias, mínimos y máximos (globales y por zona). |
| **Logging y Trazabilidad** | Cumplido | Registro estructurado de eventos en `logs/clim_app.log` vía `logger.py`. |
| **Tests Unitarios Automatizados** | Cumplido | Cobertura de validaciones y alertas en `test_app.py` con `pytest`. |
| **Entorno Virtual y Control de Versiones** | Cumplido | Ficheros `requirements.txt` y `.gitignore` configurados. |
| **Metodología Scrum** | Cumplido | Registro de dailies, Sprints, tablero Kanban y gráfico Burndown en `dailies.md`. |

---

## 🛠️ Instalación y Guía de Ejecución

### 1. Clonar e Instalar Dependencias

```bash
# Crear y activar entorno virtual
python -m venv .venv

# Linux / macOS:
source .venv/bin/activate

# Windows:
.venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Ejecutar la Aplicación Base en Terminal (MVP)

```bash
python main.py
```

### 3. Ejecutar la Suite de Test

```bash
python -m pytest -v

python -m pytest
```

### 4. (Opcional) Ejecutar la Interfaz Web (Streamlit)

```bash
streamlit run app.py
```

---

*Proyecto de Software I - Módulo I · Departamento de Resiliencia Urbana, Ayuntamiento de Madrid.*

---

## 🚀 Hoja de Ruta y Mejoras Futuras (V3.0)

Para futuras iteraciones del proyecto, se han identificado las siguientes mejoras técnicas de evolución:

* **Modularización avanzada:** Extraer las funciones de negocio `register()` y `search()` de `main.py` hacia módulos independientes (`register.py` y `search.py`), dejando `main.py` únicamente como controlador principal.
* **Estandarización de idioma:** Unificar al 100 % la nomenclatura de variables, funciones y claves del repositorio en un único idioma (inglés o español), eliminando la mezcla actual.
* **Gestión integrada:** Migrar el seguimiento Kanban directamente a **GitHub Projects** para vincular tareas y *Pull Requests* en un único entorno.

