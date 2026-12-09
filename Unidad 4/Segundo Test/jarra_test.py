import pytest  # type: ignore
from Jarra import Jarra

# Casos que debemos comprobar:
# - Caso "feliz" = cuando la función funciona según lo esperado, un caso normal
# - Casos límite = cuando la función funciona pero está al borde de fallar
# - Errores = que se lanzan los errores adecuados
# python -m pytest


# TEST JARRA CONSTRUCTOR
def test_capacidad_error_menor_o_igual_que_0():
    with pytest.raises(ValueError):
        jarra = Jarra(0)  # noqa: F841

def test_contenido_error_menor_que_0():
    with pytest.raises(ValueError):
        jarra = Jarra(1, -1)  # noqa: F841

def test_contenido_error_superior_capacidad():
    with pytest.raises(ValueError):
        jarra = Jarra(1, 2)  # noqa: F841

def test_contenido_por_defecto():
    jarra = Jarra(1)
    resultado_esperado = 0
    assert jarra.contenido == resultado_esperado

# TEST MÉTODO LLENAR
def test_llenar_jarra():
    capacidad = 800
    jarra = Jarra(capacidad)
    jarra.llenar()
    assert jarra.contenido == jarra.capacidad

# TEST MÉTODO VACIAR
def test_vaciar_jarra():
    capacidad = 800
    contenido = 800
    resultado_esperado = 0
    jarra = Jarra(capacidad, contenido)
    jarra.vaciar()
    assert jarra.contenido == resultado_esperado

# TEST MÉTODO SERVIR
def test_servir_error_cantidad_mayor_que_contenido():
    with pytest.raises(ValueError):
        capacidad = 800
        contenido = 700
        jarra = Jarra(capacidad, contenido)
        jarra.servir(800)

def test_servir_error_cantidad_menor_que_0():
    with pytest.raises(ValueError):
        capacidad = 800
        contenido = 700
        jarra = Jarra(capacidad, contenido)
        jarra.servir(-1)

def test_servir_correctamente():
    capacidad = 800
    contenido = 700
    resultado_esperado = 300
    jarra = Jarra(capacidad, contenido)
    jarra.servir(400)
    assert jarra.contenido == resultado_esperado

def test_servir_todo_el_contenido():
    capacidad = 800
    contenido = 700
    resultado_esperado = 0
    jarra = Jarra(capacidad, contenido)
    jarra.servir(700)
    assert jarra.contenido == resultado_esperado

def test_servir_0():
    capacidad = 800
    contenido = 700
    resultado_esperado = 700
    jarra = Jarra(capacidad, contenido)
    jarra.servir(0)
    assert jarra.contenido == resultado_esperado

# TEST MÉTODO LLENAR DESDE
def test_llenar_desde_vaciar():
    capacidad1 = 800
    contenido1 = 700
    capacidad2 = 700
    contenido2 = 0
    jarra1 = Jarra(capacidad1, contenido1)
    jarra2 = Jarra(capacidad2, contenido2)
    jarra2.llenar_desde(jarra1)
    assert jarra2.contenido == contenido1 + contenido2
    assert jarra1.contenido == 0

def test_llenar_desde_llenar():
    capacidad1 = 800
    contenido1 = 500
    capacidad2 = 700
    contenido2 = 300
    jarra1 = Jarra(capacidad1, contenido1)
    jarra2 = Jarra(capacidad2, contenido2)
    jarra2.llenar_desde(jarra1)
    assert jarra2.contenido == jarra2.capacidad
    assert jarra1.contenido == (contenido1 + contenido2) - capacidad2

def test_llenar_desde_jarra_vacia():
    capacidad1 = 800
    contenido1 = 0
    capacidad2 = 700
    contenido2 = 300
    jarra1 = Jarra(capacidad1, contenido1)
    jarra2 = Jarra(capacidad2, contenido2)
    jarra2.llenar_desde(jarra1)
    assert jarra2.contenido == contenido2
    assert jarra1.contenido == contenido1

# TEST MÉTODO __str__
def test_str():
    capacidad = 800
    contenido = 0
    jarra = Jarra(capacidad, contenido)
    assert jarra.__str__() == f"La Jarra tiene {capacidad} L de capacidad y contiene {contenido} L."