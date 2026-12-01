import pytest
# Importamos las funciones que vamos a poner a prueba
from validations import is_valid_date, get_valid_humidity
from alerts import evaluate_alerts


# ==============================================================================
# TEST 1: Validación correcta e incorrecta de rangos (ej. humedad 110%)
# ==============================================================================
def test_humidity_validation(monkeypatch):
    # Simulamos que el usuario escribe primero "110" (inválido) y luego "55" (válido)
    simulated_inputs = iter(["110", "55"])
    
    # Reemplazamos temporalmente input() para que lea de nuestra lista simulada
    monkeypatch.setattr("builtins.input", lambda _: next(simulated_inputs))
    
    # Llamamos a la función: debe rechazar el 110 y quedarse con el 55.0
    result = get_valid_humidity()
    
    # Comprobamos (assert) que el valor devuelto es exactamente 55.0
    assert result == 55.0


# ==============================================================================
# TEST 2: Validación de fechas válidas e inválidas
# ==============================================================================
def test_date_validation():
    # Casos que DEBEN ser válidos (True)
    assert is_valid_date("2026-12-01") is True
    assert is_valid_date("2025-07-24") is True

    # Casos que DEBEN ser inválidos (False)
    assert is_valid_date("2026-02-30") is False  # Febrero no tiene 30 días
    assert is_valid_date("2026-13-05") is False  # No existe el mes 13
    assert is_valid_date("01-12-2026") is False  # Formato invertido (DD-MM-AAAA)
    assert is_valid_date("2026/12/01") is False  # Barras en lugar de guiones
    assert is_valid_date("hoy") is False         # Texto no numérico


# ==============================================================================
# TEST 3: Comprobar que saltan las alertas de calor, viento y lluvia
# ==============================================================================
def test_evaluate_alerts():
    # 1. Caso extremo: calor >= 40°C, viento >= 70 km/h y lluvia >= 30 mm
    extreme_record = {
        "temperatura": 42.0,
        "viento": 80.0,
        "lluvia": 35.0,
        "humedad": 50.0
    }
    triggered_alerts = evaluate_alerts(extreme_record)
    
    # Verificamos que se activaron exactamente 3 alertas
    assert len(triggered_alerts) == 3
    assert any("CALOR EXTREMO" in alert for alert in triggered_alerts)
    assert any("VIENTO FUERTE" in alert for alert in triggered_alerts)
    assert any("LLUVIA INTENSA" in alert for alert in triggered_alerts)

    # 2. Caso normal: clima tranquilo sin ninguna alerta
    normal_record = {
        "temperatura": 22.0,
        "viento": 15.0,
        "lluvia": 0.0,
        "humedad": 50.0
    }
    assert evaluate_alerts(normal_record) == []
