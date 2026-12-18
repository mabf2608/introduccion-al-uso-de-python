# Miguel Ángel Bonilla Fernández

import pytest  # type: ignore
from TrianguloRectangulo import TrianguloRectangulo

# ERRORES CONSTRUCTOR


@pytest.mark.parametrize(
    "cateto_a, cateto_b, excepcion_esperada, mensaje_esperado",
    [
        ("1.1", 1.1, TypeError, "El cateto a debe ser de tipo float."),
        (1.1, "1.1", TypeError, "El cateto b debe ser de tipo float."),
        (-1.1, 1.1, ValueError, "El valor del cateto a tiene que ser mayor que 0.0 ."),
        (1.1, -1.1, ValueError, "El valor del cateto b tiene que ser mayor que 0.0"),
    ],
)
def test_constructor_errores(cateto_a, cateto_b, excepcion_esperada, mensaje_esperado):
    with pytest.raises(excepcion_esperada, match=mensaje_esperado):
        TrianguloRectangulo(cateto_a, cateto_b)


# TESTS VALIDOS CONSTRUCTOR


@pytest.mark.parametrize(
    "cateto_a, cateto_b, cateto_a_esperado, cateto_b_esperado",
    [(2.5, 2.5, 2.5, 2.5), (0.1, 0.1, 0.1, 0.1), (15.6, 8.3, 15.6, 8.3)],
)
def test_constructor_validos(cateto_a, cateto_b, cateto_a_esperado, cateto_b_esperado):
    triangulo = TrianguloRectangulo(cateto_a, cateto_b)
    assert triangulo.a == cateto_a_esperado and triangulo.b == cateto_b_esperado


def test_constructor_catetos_por_defecto():
    triangulo = TrianguloRectangulo()
    valor_por_defecto = 1.0
    assert triangulo.a == valor_por_defecto and triangulo.b == valor_por_defecto


def test_constructor_cateto_b_por_defecto():
    cateto_a = 5.3
    triangulo = TrianguloRectangulo(cateto_a)
    valor_por_defecto = 1.0
    assert triangulo.a == cateto_a and triangulo.b == valor_por_defecto


# TESTS VALIDOS CALCULAR HIPOTENUSA


@pytest.mark.parametrize(
    "cateto_a, cateto_b, resultado_esperado",
    [(2.5, 2.5, 3.54), (0.1, 0.1, 0.14), (15.6, 8.3, 17.67)],
)
def test_hipotenusa_validos(cateto_a, cateto_b, resultado_esperado):
    triangulo = TrianguloRectangulo(cateto_a, cateto_b)
    assert triangulo.calcular_hipotenusa() == resultado_esperado


# TESTS VALIDOS CALCULAR AREA


@pytest.mark.parametrize(
    "cateto_a, cateto_b, resultado_esperado",
    [(2.5, 2.5, 3.12), (0.1, 0.1, 0.01), (15.6, 8.3, 64.74)],
)
def test_area_validos(cateto_a, cateto_b, resultado_esperado):
    triangulo = TrianguloRectangulo(cateto_a, cateto_b)
    assert triangulo.calcular_area() == resultado_esperado


# TESTS VALIDOS CALCULAR PERIMETRO


@pytest.mark.parametrize(
    "cateto_a, cateto_b, resultado_esperado",
    [(2.5, 2.5, 8.54), (0.1, 0.1, 0.34), (15.6, 8.3, 41.57)],
)
def test_perimetro_validos(cateto_a, cateto_b, resultado_esperado):
    triangulo = TrianguloRectangulo(cateto_a, cateto_b)
    suma = triangulo.a + triangulo.b + triangulo.calcular_hipotenusa()
    assert suma == resultado_esperado


# TESTS VALIDOS ES ISOSCELES


@pytest.mark.parametrize(
    "cateto_a, cateto_b, resultado_esperado",
    [(2.5, 2.5, True), (0.1, 0.1, True), (15.6, 8.3, False)],
)
def test_es_isosceles_validos(cateto_a, cateto_b, resultado_esperado):
    triangulo = TrianguloRectangulo(cateto_a, cateto_b)
    assert triangulo.es_isosceles() == resultado_esperado
