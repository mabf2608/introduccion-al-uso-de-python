import pytest  # type: ignore
from libreria import *

# Casos que debemos comprobar:
# - Caso "feliz" = cuando la función funciona según lo esperado, un caso normal
# - Casos límite = cuando la función funciona pero está al borde de fallar
# - Errores = que se lanzan los errores adecuados
# python -m pytest


# TEST SUMATORIO
def test_sumatorio_de_0():
    entrada = 0
    resultado_esperado = 0
    resultado_obtenido = sumatorio(entrada)
    assert resultado_obtenido == resultado_esperado


def test_sumatorio_1():
    # 1. Preparación
    entrada = 3
    resultado_esperado = 6
    # 2. Acción
    resultado_obtenido = sumatorio(entrada)
    # 3. Validación
    assert resultado_obtenido == resultado_esperado


def test_sumatorio_error_menor_que_cero():
    with pytest.raises(ValueError):
        sumatorio(-1)


def test_sumatorio_error_tipo_string():
    with pytest.raises(TypeError):
        sumatorio("hola")  # type: ignore


def test_sumatorio_error_tipo_bool():
    with pytest.raises(TypeError):
        sumatorio(True)


def test_sumatorio_error_tipo_double():
    with pytest.raises(TypeError):
        sumatorio(3.0) # type: ignore

@pytest.mark.parametrize("entrada, salida", [
    (1,1),
    (4,10),
    (10,55),
    (50,1275)
])

def test_sumatorio_parametrizado(entrada, salida):
    assert sumatorio(entrada) == salida


# TEST FACTORIAL
def test_factorial_de_1():
    entrada = 1
    resultado_esperado = 1
    resultado_obtenido = factorial(entrada)
    assert resultado_obtenido == resultado_esperado


def test_factorial_de_4():
    entrada = 4
    resultado_esperado = 24
    resultado_obtenido = factorial(entrada)
    assert resultado_obtenido == resultado_esperado


def test_factorial_error_menor_que_uno():
    with pytest.raises(ValueError):
        factorial(-1)
