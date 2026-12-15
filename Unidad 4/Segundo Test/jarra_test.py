import pytest  # type: ignore
from Jarra import Jarra

# Casos que debemos comprobar:
# - Caso "feliz" = cuando la función funciona según lo esperado, un caso normal
# - Casos límite = cuando la función funciona pero está al borde de fallar
# - Errores = que se lanzan los errores adecuados
# python -m pytest


# TEST JARRA CONSTRUCTOR
def test_constructor_contenido_por_defecto():
    # 1. Preparar
    contenido_esperado = 0
    # 2. Actuar
    jarra = Jarra(100)
    contenido_real = jarra.contenido
    # 3. Comprobar
    assert contenido_real == contenido_esperado


@pytest.mark.parametrize(
    "capacidad, contenido, excepcion_esperada, mensaje_esperado",
    [
        (0, 0, ValueError, "La capacidad tiene que ser superior a 0."),
        (1, -1, ValueError, "El contenido tiene que ser superior o igual a 0."),
        (1, 2, ValueError, "El contenido tiene que ser menor o igual a la capacidad."),
    ],
)
def test_constructor_jarra_error(
    capacidad, contenido, excepcion_esperada, mensaje_esperado
):
    with pytest.raises(excepcion_esperada, match=mensaje_esperado):
        Jarra(capacidad, contenido)


# def test_constructor_capacidad_error_menor_o_igual_que_0():
#    with pytest.raises(ValueError):
#        jarra = Jarra(0)

# def test_constructor_contenido_error_menor_que_0():
#    with pytest.raises(ValueError):
#        jarra = Jarra(1, -1)

# def test_constructor_contenido_error_superior_capacidad():
#    with pytest.raises(ValueError):
#        jarra = Jarra(1, 2)


# TEST MÉTODO LLENAR
@pytest.mark.parametrize(
    "capacidad, contenido_inicial, contenido_final",
    [(800, 0, 800), (800, 800, 800), (800, 400, 800)],
)
def test_llenar_jarra(capacidad, contenido_inicial, contenido_final):
    jarra = Jarra(capacidad, contenido_inicial)
    jarra.llenar()
    assert jarra.contenido == contenido_final


# def test_llenar_jarra():
#    capacidad = 800
#    contenido_esperado = 800
#    jarra = Jarra(capacidad)
#    jarra.llenar()
#    contenido_real = jarra.contenido
#    assert contenido_esperado == contenido_real


# TEST MÉTODO VACIAR
@pytest.mark.parametrize(
    "capacidad, contenido_inicial, contenido_final",
    [(800, 0, 0), (800, 800, 0), (800, 400, 0)],
)
def test_vaciar_jarra(capacidad, contenido_inicial, contenido_final):
    jarra = Jarra(capacidad, contenido_inicial)
    jarra.vaciar()
    assert jarra.contenido == contenido_final


# def test_vaciar_jarra():
#    capacidad = 800
#    contenido = 800
#    contenido_esperado = 0
#    jarra = Jarra(capacidad, contenido)
#    jarra.vaciar()
#    contenido_real = jarra.contenido
#    assert contenido_esperado == contenido_real


# TEST MÉTODO SERVIR
@pytest.mark.parametrize(
    "capacidad, contenido, cantidad_servir, excepcion_esperada, mensaje_esperado",
    [
        (
            800,
            700,
            800,
            ValueError,
            "La cantidad a servir no puede ser mayor que el contenido de la jarra ni menor que 0.",
        ),
        (
            800,
            700,
            -1,
            ValueError,
            "La cantidad a servir no puede ser mayor que el contenido de la jarra ni menor que 0.",
        ),
    ],
)
def test_servir_jarra_error(
    capacidad, contenido, cantidad_servir, excepcion_esperada, mensaje_esperado
):
    jarra = Jarra(capacidad, contenido)
    with pytest.raises(excepcion_esperada, match=mensaje_esperado):
        jarra.servir(cantidad_servir)


# def test_servir_error_cantidad_mayor_que_contenido():
#    capacidad = 800
#    contenido = 700
#    jarra = Jarra(capacidad, contenido)
#    with pytest.raises(ValueError):
#        jarra.servir(800)

# def test_servir_error_cantidad_menor_que_0():
#    capacidad = 800
#    contenido = 700
#    jarra = Jarra(capacidad, contenido)
#    with pytest.raises(ValueError):
#        jarra.servir(-1)


@pytest.mark.parametrize(
    "capacidad, contenido, cantidad_servir, contenido_final",
    [(800, 700, 700, 0), (800, 700, 0, 700), (800, 700, 400, 300), (800, 0, 0, 0)],
)
def test_servir_parametrizado(capacidad, contenido, cantidad_servir, contenido_final):
    jarra = Jarra(capacidad, contenido)
    jarra.servir(cantidad_servir)
    assert jarra.contenido == contenido_final


# def test_servir_correctamente():
#    capacidad = 800
#    contenido = 700
#    contenido_esperado = 300
#    jarra = Jarra(capacidad, contenido)
#    jarra.servir(400)
#    contenido_real = jarra.contenido
#    assert contenido_esperado == contenido_real

# def test_servir_todo_el_contenido():
#    capacidad = 800
#    contenido = 700
#    contenido_esperado = 0
#    jarra = Jarra(capacidad, contenido)
#    jarra.servir(700)
#    contenido_real = jarra.contenido
#    assert contenido_esperado == contenido_real

# def test_servir_0():
#    capacidad = 800
#    contenido = 700
#    contenido_esperado = 700
#    jarra = Jarra(capacidad, contenido)
#    jarra.servir(0)
#    contenido_real = jarra.contenido
#    assert contenido_esperado == contenido_real


# TEST MÉTODO LLENAR DESDE
@pytest.mark.parametrize(
    "capacidad1, contenido1, capacidad2, contenido2, contenido_esperado1, contenido_esperado2",
    [
        (800, 700, 700, 0, 0, 700),
        (800, 500, 700, 300, 100, 700),
        (800, 0, 700, 300, 0, 300),
        (800, 800, 700, 700, 800, 700),
        (800, 500, 800, 300, 0, 800),
    ],
)
def test_llenar_desde_parametrizado(
    capacidad1,
    contenido1,
    capacidad2,
    contenido2,
    contenido_esperado1,
    contenido_esperado2,
):
    jarra1 = Jarra(capacidad1, contenido1)
    jarra2 = Jarra(capacidad2, contenido2)
    jarra2.llenar_desde(jarra1)
    assert (
        contenido_esperado1 == jarra1.contenido
        and contenido_esperado2 == jarra2.contenido
    )


# def test_llenar_desde_vaciar():
#    capacidad1 = 800
#    contenido1 = 700
#    capacidad2 = 700
#    contenido2 = 0
#    contenido_esperado1 = 0
#    contenido_esperado2 = contenido1 + contenido2
#    jarra1 = Jarra(capacidad1, contenido1)
#    jarra2 = Jarra(capacidad2, contenido2)
#    jarra2.llenar_desde(jarra1)
#    contenido_real1 = jarra1.contenido
#    contenido_real2 = jarra2.contenido
#    assert contenido_esperado2 == contenido_real2 and contenido_esperado1 == contenido_real1

# def test_llenar_desde_llenar():
#    capacidad1 = 800
#    contenido1 = 500
#    capacidad2 = 700
#    contenido2 = 300
#    contenido_esperado1 = (contenido1 + contenido2) - capacidad2
#    contenido_esperado2 = capacidad2
#    jarra1 = Jarra(capacidad1, contenido1)
#    jarra2 = Jarra(capacidad2, contenido2)
#    jarra2.llenar_desde(jarra1)
#    contenido_real1 = jarra1.contenido
#    contenido_real2 = jarra2.contenido
#    assert contenido_esperado2 == contenido_real2 and contenido_esperado1 == contenido_real1

# def test_llenar_desde_jarra_vacia():
#    capacidad1 = 800
#    contenido1 = 0
#    capacidad2 = 700
#    contenido2 = 300
#    contenido_esperado1 = contenido1
#    contenido_esperado2 = contenido2
#    jarra1 = Jarra(capacidad1, contenido1)
#    jarra2 = Jarra(capacidad2, contenido2)
#    jarra2.llenar_desde(jarra1)
#    contenido_real1 = jarra1.contenido
#    contenido_real2 = jarra2.contenido
#    assert contenido_esperado2 == contenido_real2 and contenido_esperado1 == contenido_real1


# TEST MÉTODO __str__
def test_str():
    capacidad = 800
    contenido = 0
    jarra = Jarra(capacidad, contenido)
    resultado_esperado = (
        f"La Jarra tiene {capacidad} L de capacidad y contiene {contenido} L."
    )
    resultado_real = str(jarra)
    assert resultado_esperado == resultado_real
