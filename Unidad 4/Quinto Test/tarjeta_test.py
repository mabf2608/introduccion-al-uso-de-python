import pytest  # type: ignore
from Tarjeta import *

# Casos que debemos comprobar:
# - Caso "feliz" = cuando la función funciona según lo esperado, un caso normal
# - Casos límite = cuando la función funciona pero está al borde de fallar
# - Errores = que se lanzan los errores adecuados
# python -m pytest

#ERRORES CONSTRUCTOR TARJETA

@pytest.mark.parametrize(
    "titular, saldo, excepcion_esperada, mensaje_esperado", [
        (123, 0.0, TypeError, "El tipo del titular tiene que ser str."),
        ("Miguel Ángel", "12.4", TypeError, "El tipo del saldo tiene que ser float."),
        ("Miguel Ángel", -1.34, ValueError, "El saldo no puede ser menor que 0.0.")
    ]
)

def test_constructor_tarjeta_errores(titular, saldo, excepcion_esperada, mensaje_esperado):
    with pytest.raises(excepcion_esperada, match = mensaje_esperado):
        Tarjeta(titular, saldo)

#ERRORES FUNCIÓN PAGAR

@pytest.mark.parametrize(
    "titular, saldo, cantidad, excepcion_esperada, mensaje_esperado", [
        ("Miguel Ángel", 500.0, "12", TypeError, "El tipo de cantidad tiene que ser float."),
        ("Miguel Ángel", 500.0, -1.8, ValueError, "La cantidad no puede ser menor que 0.0."),
        ("Miguel Ángel", 500.0, 600.0, ValueError, "Saldo insuficiente, operación cancelada."),
    ]
)

def test_tarjeta_pagar_errores(titular, saldo, cantidad, excepcion_esperada, mensaje_esperado):
    tarjeta = Tarjeta(titular, saldo)
    with pytest.raises(excepcion_esperada, match = mensaje_esperado):
        tarjeta.pagar(cantidad)

#ERRORES FUNCIÓN INGRESO

@pytest.mark.parametrize(
    "titular, saldo, cantidad, excepcion_esperada, mensaje_esperado", [
        ("Miguel Ángel", 500.0, "12", TypeError, "El tipo de cantidad tiene que ser float."),
        ("Miguel Ángel", 500.0, -1.8, ValueError, "La cantidad no puede ser menor que 0.0."),
    ]
)

def test_tarjeta_recibir_ingreso_errores(titular, saldo, cantidad, excepcion_esperada, mensaje_esperado):
    tarjeta = Tarjeta(titular, saldo)
    with pytest.raises(excepcion_esperada, match = mensaje_esperado):
        tarjeta.recibir_ingreso(cantidad)

# TESTS VALIDOS CONSTRUCTOR TARJETA

@pytest.mark.parametrize(
    "titular, saldo, saldo_esperado",
    [
        ("Miguel Angel Bonilla", 250.01, 250.01),
        ("Miguel Angel Bonilla", 0.0, 0.0),
        ("Miguel Angel Bonilla", 25000.0, 25000.0),
    ],
)

def tests_constructor_tarjeta_validos(titular, saldo, saldo_esperado):
    tarjeta = Tarjeta(titular, saldo)
    assert tarjeta.saldo == saldo_esperado

def test_constructor_saldo_por_defecto():
    saldo_esperado = 0.0
    titular = "Miguel Angel Bonilla"
    tarjeta = Tarjeta(titular)
    assert tarjeta.saldo == saldo_esperado

# TESTS VALIDOS FUNCION PAGAR

@pytest.mark.parametrize(
    "titular, saldo, cantidad, saldo_esperado",
    [
        ("Miguel Angel Bonilla", 250.01, 250.01, 0.0),
        ("Miguel Angel Bonilla", 0.0, 0.0, 0.0),
        ("Miguel Angel Bonilla", 250.01, 0.0, 250.01),
        ("Miguel Angel Bonilla", 250.01, 100.0, 150.01)
    ],
)

def tests_funcion_pagar_tarjeta_validos(titular, saldo, cantidad, saldo_esperado):
    tarjeta = Tarjeta(titular, saldo)
    tarjeta.pagar(cantidad)
    assert tarjeta.saldo == saldo_esperado

# TESTS VALIDOS FUNCION RECIBIR INGRESO

@pytest.mark.parametrize(
    "titular, saldo, cantidad, saldo_esperado",
    [
        ("Miguel Angel Bonilla", 250.01, 250.01, 500.02),
        ("Miguel Angel Bonilla", 0.0, 0.0, 0.0),
        ("Miguel Angel Bonilla", 250.01, 0.0, 250.01),
        ("Miguel Angel Bonilla", 250.01, 100.0, 350.01)
    ],
)

def tests_funcion_recibir_ingreso_validos(titular, saldo, cantidad, saldo_esperado):
    tarjeta = Tarjeta(titular, saldo)
    tarjeta.recibir_ingreso(cantidad)
    assert tarjeta.saldo == saldo_esperado