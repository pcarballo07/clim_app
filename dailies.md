# 📋 Dailies - App Climática (Equipo 4)

> **Equipo (6 coders):** Nayibeth (SM), Pablo (PO), Carmen, Oscar, Kira y Adolfo.
> **Dinámica:** *Mob Programming* (pantalla compartida rotativa).
> **Calendario lectivo (L-V):** No se trabaja ni se hacen commits los fines de semana (28–29 nov y 5–6 dic).
> **Indicador:** 🔴 **`[DESVIACIÓN]`** si el trabajo real difirió de lo planificado en Trello.

---

### 📅 Día 1 | 23/11/2026 | Sprint 0 (23/11)
* **Coder en pantalla:** Nayibeth / Pablo
* **Tarjetas Trello:** `Tarea 1: Setup y arranque del equipo`
* **¿Qué hicimos?**
  * [x] Análisis de requisitos y definición de roles.
  * [x] Creación del tablero Trello con etiquetas y Sprints.
* **¿Qué haremos hoy?** Crear repo en GitHub y configurar entornos `.venv`.
* **¿Bloqueos?** Ninguno.

---

### 📅 Día 2 | 24/11/2026 | Sprint 1 (24/11 – 30/11)
* **Coder en pantalla:** Pablo
* **Tarjetas Trello:** `Tarea 2: Datos iniciales (Mock)` | `Tarea 5: Menú principal en consola`
* **¿Qué hicimos?**
  * [x] Creación del repositorio `clim_app`, `.gitignore` y `.venv`.
  * [x] Definición de *Product Backlog* y *Definition of Done*.
* **¿Qué haremos hoy?** Crear estructura de carpetas (`main.py`, `validations.py`, `store.py`, `alerts.py`) y dataset JSON.
* **¿Bloqueos?** Ninguno.

---

### 📅 Día 3 | 25/11/2026 | Sprint 1 (24/11 – 30/11)
* **Coder en pantalla:** Carmen
* **Tarjetas Trello:** `Tarea 3: Lectura/guardado JSON` | `Tarea 6: Captura de datos` | `Tarea 7: Validación fechas y rangos`
* **¿Qué hicimos?**
  * [x] Dataset histórico real (`data/mock_real.json`).
  * [x] Esqueleto de menú (`main.py`), lectura (`store.py`) y validaciones (`validations.py`).
* **¿Qué haremos hoy?** Hacer *merge* de la PR `feat/validaciones` y conectar inputs con `try/except`.
* **¿Bloqueos?** Formato de fecha confirmado (`AAAA-MM-DD`).

---

### 📅 Día 4 | 26/11/2026 | Sprint 1 (24/11 – 30/11)
* **Coder en pantalla:** Nayibeth
* **Tarjetas Trello:** `Tarea 4: Control de duplicados`
* **¿Qué hicimos?**
  * [x] *Merge* de `validations.py` en `main` y sincronización de los 6 coders.
  * [x] Avance en registro y guardado de datos.
* **¿Qué haremos hoy?** Probar flujo de registro con datos válidos e inválidos.
* **¿Bloqueos?** Ninguno.

---

### 📅 Día 5 | 27/11/2026 | Sprint 1 (24/11 – 30/11)
* **Coder en pantalla:** Carmen
* **Tarjetas Trello:** `Tarea 3: Lectura/guardado JSON` | `Tarea 4: Control de duplicados`
* **¿Qué hicimos?**
  * [x] Ajuste de lectura/escritura JSON en `store.py`.
  * [x] Verificación de duplicados por fecha y zona.
* **¿Qué haremos hoy?** Cerrar tarjetas del Sprint 1 en Trello.
* **¿Bloqueos?** Ninguno.

---

### 📅 Día 6 | 30/11/2026 | Sprint 1 (24/11 – 30/11) — Cierre Sprint 1
* **Coder en pantalla:** Oscar
* **Tarjetas Trello:** Cierre `Tareas 2 a 7` (`Done ✅`)
* **¿Qué hicimos?**
  * [x] Demo corta del MVP mínimo (registro validado + guardado JSON).
  * [x] Retrospectiva Sprint 1 (Acuerdos: actualizar `dailies.md` en tiempo real e investigar antes de la sesión de equipo).
* **¿Qué haremos hoy?** Arrancar Sprint 2 (`Tarea 8` y `Tarea 9`).
* **¿Bloqueos?** Ninguno.

---

### 📅 Día 7 | 01/12/2026 | Sprint 2 (01/12 – 09/12)
* **Coder en pantalla:** Pablo
* **Tarjetas Trello:** `Tarea 8: Consulta y filtrado por zona` | `Tarea 9: Sistema de alertas automáticas`
* **Estado:** 🔴 **`[DESVIACIÓN]`** *En Trello se marcaron cerradas la 8 y la 9, pero en sesión nos centramos en verificar alertas y definir umbrales.*
* **¿Qué hicimos?**
  * [x] Verificación de `alerts.py` y definición de rangos de riesgo.
* **¿Qué haremos hoy?** Integrar alertas en `main.py` y crear `logger.py`.
* **¿Bloqueos?** Temporal en definición de rangos (resuelto).

---

### 📅 Día 8 | 02/12/2026 | Sprint 2 (01/12 – 09/12)
* **Coder en pantalla:** Adolfo y Kira
* **Tarjetas Trello:** `Tarea 10: Sistema de Logs` *(Adolfo)* | `Tarea 11: Tests pytest` *(Kira)*
* **Estado:** 🔴 **`[DESVIACIÓN]`** *En Trello figuran en curso la 10 y la 11, pero hoy terminamos de integrar alertas de temperatura/humedad en `main.py` y creamos `logger.py`.*
* **¿Qué hicimos?**
  * [x] Rangos finales de temperatura y humedad integrados en `main.py`.
  * [x] Módulo `logger.py` preparado y `dailies.md` actualizado.
* **¿Qué haremos hoy?** Conectar `log` en `main.py` y empezar `tests/test_app.py`.
* **¿Bloqueos?** Ninguno.

---

### 📅 Día 9 | 03/12/2026 | Sprint 2 (01/12 – 09/12)
* **Coder en pantalla:** Pablo / Oscar
* **Tarjetas Trello:** `Tarea 14: Estadísticas básicas (Deseable - Pablo)` | `Tarea 15: Interfaz gráfica (Oscar)`
* **Estado:** 🔴 **`[DESVIACIÓN]`** *En Trello seguían abiertas las tareas 10 (Logs) y 11 (Tests), pero ayer nos centramos en implementar las estadísticas completas por zona y la base de la interfaz en Streamlit.*
* **¿Qué hicimos?**
  * [x] Estadísticas completas por zona (`get_zone_stats` en `store.py` y `stats()` en `main.py`).
  * [x] Base de la interfaz gráfica creada en Streamlit.
* **¿Qué haremos hoy?** Ajustes visuales en Streamlit (fondos por clima y legibilidad), cierre de `README.md` y preparación del *speech* antes del puente.
* **¿Bloqueos?** Ninguno.

---

### 📅 Día 10 | 04/12/2026 | Sprint 2 (01/12 – 09/12) — Cierre Técnico y Speech
* **Coder en pantalla:** Oscar
* **Tarjetas Trello:** `Tarea 15: Interfaz gráfica (Oscar)` | `Tarea 12: Documentación README.md` | `Tarea 13: Preparación speech`
* **Estado:** 🔴 **`[DESVIACIÓN]`** *Adelantamos el cierre completo de documentación, Streamlit y preparación del speech hoy antes del puente festivo (5 al 8 de diciembre).*
* **¿Qué hicimos?**
  * [x] Ajustes finales de presentación en Streamlit (fondos dinámicos por estado climático y legibilidad).
  * [x] Redacción completa de `README.md` y cierre de tarjetas técnicas (`10`, `11`, `12`, `14` y `15`).
  * [x] Guion (*speech*) y reparto de tiempos preparados para la presentación oral.
* **¿Qué haremos el próximo día lectivo (09/12)?** Ensayo rápido previo y presentación oral en directo ante el Ayuntamiento.
* **¿Bloqueos?** Ninguno.

---

> 🗓️ **Puente Festivo (05/12/2026 – 08/12/2026):** Días no lectivos (fin de semana + festivos nacionales). Sin actividad de desarrollo.

---

### 📅 Día 11 (Lectivo) | 09/12/2026 | Sprint 2 — Presentación Oral
* **Coder en pantalla:** Equipo completo (6 coders: Nayibeth, Carmen, Oscar, Pablo, Adolfo y Kira)
* **Tarjetas Trello:** `Tarea 13: Presentación Oral (Día 13)` *(Done ✅)*
* **¿Qué hicimos?**
  * [ ] Repaso rápido de arranque y demo en vivo en directo (consola + Streamlit).
  * [ ] Exposición oral completa del proyecto ante el Ayuntamiento.
* **¿Bloqueos?** Ninguno.
