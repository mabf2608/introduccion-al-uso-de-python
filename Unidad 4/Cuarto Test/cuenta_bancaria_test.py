import pytest  # type: ignore
from CuentaBancaria import CuentaBancaria

# Test para CuentaBancaria:
#  - Cubrir los casos "Felices" y "Limite"
#  - Programar las excepciones y probarlas


# ERRORES CONSTRUCTOR
@pytest.mark.parametrize(
    "titular, saldo, excepcion_esperada, mensaje_esperado",
    [
        ("Miguel Angel Bonilla", 25, TypeError, "El saldo debe ser un float."),
        ("Miguel Angel Bonilla", True, TypeError, "El saldo debe ser un float."),
        (25, 30.03, TypeError, "El nombre del titular debe ser un str."),
        (
            "Miguel Angel Bonilla",
            -1.0,
            ValueError,
            "El saldo debe ser igual o superior a cero",
        ),
    ],
)

def test_constructor_errores(titular, saldo, excepcion_esperada, mensaje_esperado):
    with pytest.raises(excepcion_esperada, match=mensaje_esperado):
        CuentaBancaria(titular, saldo)


# ERRORES FUNCION DEPOSITAR
@pytest.mark.parametrize(
    "cantidad, excepcion_esperada, mensaje_esperado",
    [
        (300, TypeError, "La cantidad debe ser un float."),
        (True, TypeError, "La cantidad debe ser un float."),
        (
            -1.0,
            ValueError,
            "La cantidad debe ser igual o superior a cero",
        ),
    ],
)

def test_depositar_errores(cantidad, excepcion_esperada, mensaje_esperado):
    cuenta1 = CuentaBancaria("Miguel Angel Bonilla", 250.50)
    with pytest.raises(excepcion_esperada, match=mensaje_esperado):
        cuenta1.depositar(cantidad)

# ERRORES FUNCION RETIRAR
@pytest.mark.parametrize(
    "cantidad, excepcion_esperada, mensaje_esperado",
    [
        (300, TypeError, "La cantidad debe ser un float."),
        (True, TypeError, "La cantidad debe ser un float."),
        (
            -1.0,
            ValueError,
            "La cantidad debe ser igual o superior a cero",
        ),
        (649.99, ValueError, "La cantidad no puede ser superior al saldo.")
    ],
)

def test_retirar_errores(cantidad, excepcion_esperada, mensaje_esperado):
    cuenta1 = CuentaBancaria("Miguel Angel Bonilla", 250.50)
    with pytest.raises(excepcion_esperada, match=mensaje_esperado):
        cuenta1.retirar(cantidad)

# TESTS VALIDOS CONSTRUCTOR
@pytest.mark.parametrize(
    "titular, saldo, titular_esperado, saldo_esperado",
    [
        ("Miguel Angel Bonilla", 250.01, "Miguel Angel Bonilla", 250.01),
        ("Miguel Angel Bonilla", 0.0, "Miguel Angel Bonilla", 0.0),
    ],
)
def test_constructor_validos(titular, saldo, titular_esperado, saldo_esperado):
    cuenta1 = CuentaBancaria(titular, saldo)
    assert cuenta1.titular == titular_esperado and cuenta1.saldo == saldo_esperado

def test_constructor_saldo_por_defecto():
    saldo_esperado = 0.0
    titular = "Miguel Angel Bonilla"
    cuenta1 = CuentaBancaria(titular)
    assert cuenta1.saldo == saldo_esperado and cuenta1.titular == titular

# TESTS VALIDOS DEPOSITAR
@pytest.mark.parametrize(
    "titular, saldo, cantidad, titular_esperado, saldo_esperado",
    [
        ("Miguel Angel Bonilla", 250.01, 300.99, "Miguel Angel Bonilla", 551.0),
        ("Miguel Angel Bonilla", 0.0, 300.99, "Miguel Angel Bonilla", 300.99),
        ("Miguel Angel Bonilla", 250.01, 0.0, "Miguel Angel Bonilla", 250.01),
    ],
)
def test_depositar_validos(titular, saldo, cantidad, titular_esperado, saldo_esperado):
    cuenta1 = CuentaBancaria(titular, saldo)
    cuenta1.depositar(cantidad)
    assert cuenta1.titular == titular_esperado and cuenta1.saldo == saldo_esperado

# TESTS VALIDOS RETIRAR
@pytest.mark.parametrize(
    "titular, saldo, cantidad, titular_esperado, saldo_esperado",
    [
        ("Miguel Angel Bonilla", 551.00, 300.99, "Miguel Angel Bonilla", 250.01),
        ("Miguel Angel Bonilla", 300.99, 300.99, "Miguel Angel Bonilla", 0.0),
        ("Miguel Angel Bonilla", 250.01, 0.0, "Miguel Angel Bonilla", 250.01),
    ],
)

def test_retirar_validos(titular, saldo, cantidad, titular_esperado, saldo_esperado):
    cuenta1 = CuentaBancaria(titular, saldo)
    cuenta1.retirar(cantidad)
    assert cuenta1.titular == titular_esperado and cuenta1.saldo == saldo_esperado

#TEST MÉTODO __str__
def test_str():
    titular = "Miguel Angel Bonilla"
    saldo = 250.01
    resultado_final = f"Cuenta de {titular} | Saldo = {saldo}"
    cuenta1 = CuentaBancaria(titular, saldo)
    resultado_real = str(cuenta1)
    assert resultado_final == resultado_real

