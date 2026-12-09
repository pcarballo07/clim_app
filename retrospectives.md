# 🔄 Registro de Retrospectivas - App Climática Ayuntamiento (Equipo 4)

> **Equipo (6 coders):** Nayibeth (SM), Pablo (PO), Carmen, Oscar, Kira y Adolfo.
> **Objetivo:** Analizar cómo trabajamos juntos en cada Sprint para mejorar procesos, comunicación y calidad técnica.

---

## 🏃‍♂️ Retrospectiva Sprint 1 (Cierre: 30/11/2026)
**Enfoque del Sprint:** MVP Mínimo (Estructura JSON, validaciones de fecha/rangos, control de duplicados y menú en consola).

### 🟢 ¿Qué salió bien? (*Keep*)
* **Cohesión del equipo:** Nos adaptamos rápido pasando a *Mob Programming* (pantalla compartida rotativa), evitando que nadie se quedara bloqueado solo.
* **Calidad de datos:** Definimos un dataset real de Madrid (`data/mock_real.json`) y blindamos la entrada de datos con validaciones estrictas (`validations.py`) y control de duplicados.
* **Flujo Git protegido:** Trabajamos en ramas (`feat/...`) y resolvimos conflictos de fusión en equipo antes de llevar cambios a `main`.

### 🔴 ¿Qué debemos mejorar? (*Problem*)
* **Desfase con la documentación:** En ocasiones actualizábamos `dailies.md` al día siguiente en lugar de hacerlo en directo al terminar la sesión.
* **Falta de preparación previa:** Llegábamos a la sesión de código sin haber investigado antes conceptos clave (como manejo de fechas o conflictos en Git), perdiendo minutos de clase.
* **Nombres de archivos dispares:** Mezclamos nombres en español e inglés al principio (`almacenamiento.py` vs `store.py`).

### 🎯 Acciones de Mejora Acordadas (*Try* para el Sprint 2)
* [x] **Actualizar `dailies.md` en tiempo real** durante los últimos 5 minutos de cada jornada.
* [x] **Compromiso de investigación previa:** Revisar la documentación o sintaxis antes de entrar a programar en pantalla compartida.
* [x] **Unificar nomenclatura** en todo el repositorio (`store.py`, `validations.py`, `alerts.py`, `logger.py`).

---

## 🏃‍♀️ Retrospectiva Sprint 2 y Cierre de Proyecto (04/12/2026)
**Enfoque del Sprint:** Consultas por zona, sistema de alertas, logs, tests con `pytest`, estadísticas, interfaz Streamlit y presentación oral.

### 🟢 ¿Qué salió bien? (*Keep*)
* **Cumplimiento de acuerdos del Sprint 1:** Mejoramos el ritmo de trabajo gracias a la investigación previa y mantuvimos la rotación diaria de pantalla compartida entre los 6 coders.
* **Valor añadido al cliente (V2.0):** Además de cumplir todos los requisitos imprescindibles del MVP (consola, alertas, logs y tests), logramos implementar estadísticas completas y una interfaz visual en **Streamlit** con fondos dinámicos y alta legibilidad.
* **Planificación anticipada:** Dejamos todo el código, la documentación (`README.md`) y el guion (*speech*) cerrados el viernes 04/12 antes del puente festivo (5–8 dic).

### 🔴 ¿Qué debemos mejorar? (*Problem*)
* **Desviaciones entre Trello y el trabajo real:** En varios días adelantamos tareas (como alertas, estadísticas o Streamlit) antes de cerrar formalmente tarjetas previas en el tablero (como logs o tests), generando desfase visual en Trello.
* **Gestión de branches en mob programming:** Al trabajar todos en una misma pantalla, a veces agrupamos varias mejoras en una sola rama en lugar de hacer micro-ramas por tarjeta.

### 💡 Lecciones Aprendidas para Futuros Proyectos
* **Sincronizar Trello al instante:** Mover las tarjetas en el tablero en el mismo momento en que cambiamos de tarea en clase para que el tablero refleje siempre la realidad.
* **Separar lógica de interfaz:** Tener las funciones de datos y validación aisladas (`store.py`, `validations.py`, `alerts.py`) nos permitió conectar **Streamlit** sobre el mismo motor sin reescribir la lógica de negocio.

---

## 🏁 Retrospectiva Final de Proyecto y Lecciones para Futuros Sprints (09/12/2026)
**Hito:** Cierre del proyecto **ClimApp** y presentación oral ante el cliente (Ayuntamiento de Madrid).

### 🔧 Mejoras Técnicas Pendientes (Deuda Técnica / Hoja de Ruta V3.0)
Si el proyecto continúa evolucionando en futuras iteraciones, acordamos priorizar estas dos mejoras de arquitectura:
1. **Modularización y refactorización:** Extraer funciones principales de `main.py` como `register()` y `search()` a módulos independientes y únicos (por ejemplo, `register.py` y `search.py`), dejando `main.py` exclusivamente como punto de entrada y controlador del menú.
2. **Estandarización de idioma (Inglés vs. Español):** Unificar la nomenclatura del código (variables, nombres de funciones, mensajes y claves) al 100 % en inglés o 100 % en español, eliminando la mezcla actual entre funciones en inglés (`validate_date`, `download`) y claves/variables en español (`fecha`, `zona`, `es_valido`).

---

### 💡 Feedback de Presentación y Aprendizajes para el Próximo Proyecto
Tras evaluar nuestra exposición y observar las presentaciones de los demás equipos, establecemos estas **5 buenas prácticas obligatorias** para nuestro próximo proyecto:

* [x] **Material multimedia centralizado en el repositorio:** Incluir en `README.md` los enlaces directos a la presentación (PPT), vídeo demo, tablero Kanban y código QR *(ya aplicado en este cierre)*.
* [ ] **Presentación en modo *teleprompter* y *storytelling*:** Estructurar el discurso como una historia conectada de principio a fin (problema real ➡️ solución ➡️ impacto) apoyada en un guion visual ágil que evite leer diapositivas o improvisar.
* [ ] **Oratoria y control estricto de tiempos:** Ensayar con cronómetro real antes de la entrega para clavar los minutos asignados sin acelerar al final ni dejar partes sin explicar.
* [ ] **Kanban integrado directamente en GitHub (GitHub Projects):** Centralizar la gestión de tareas, *Issues* y tablero Kanban dentro del propio GitHub para evitar duplicidad de herramientas y mantener sincronizados código y tablero automáticamente.
* [ ] **Re-definición de roles y distribución de tareas:** Ajustar el reparto de responsabilidades desde el Sprint 0 según las fortalezas de cada coder y la carga real de trabajo (equilibrando desarrollo, testing, documentación y presentación).
