import pytest
from src.validadores_co import validar_cedula, calcular_iva, parsear_monto_co

# --- Pruebas para validar_cedula ---
def test_validar_cedula_correcta():
    assert validar_cedula("1020304050") is True
    assert validar_cedula("79123456") is True

def test_validar_cedula_con_letras():
    assert validar_cedula("102030A050") is False

def test_validar_cedula_tipo_incorrecto():
    with pytest.raises(TypeError):
        validar_cedula(1020304050)

# --- Pruebas para calcular_iva ---
def test_calcular_iva_estandar():
    assert calcular_iva(100000.0) == 19000.0

def test_calcular_iva_monto_negativo():
    with pytest.raises(ValueError):
        calcular_iva(-50000.0)

# --- Pruebas para parsear_monto_co ---
def test_parsear_monto_co_valido():
    assert parsear_monto_co("$ 1.250.000,50") == 1250000.50

def test_parsear_monto_co_vacio():
    assert parsear_monto_co("   ") == 0.0

def test_parsear_monto_co_invalido():
    with pytest.raises(ValueError):
        parsear_monto_co("Cien mil pesos")

def test_parsear_monto_co_tipo_incorrecto():
    with pytest.raises(TypeError):
        parsear_monto_co(1250000)