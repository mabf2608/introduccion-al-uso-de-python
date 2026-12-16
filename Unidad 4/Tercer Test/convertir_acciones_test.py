import pytest  # type: ignore
from convertir_acciones import convertir_acciones

# Test para convertir_acciones:
#  - Cubrir los casos "Felices" y "Limite"
#  - Programar las excepciones y probarlas


# ERRORES
@pytest.mark.parametrize(
    "compania, cantidad, unidad, excepcion_esperada, mensaje_esperado",
    [
        (
            "MERCEDES",
            1,
            "euro",
            ValueError,
            "Las compañías válidas son NVDA, SONY y BMW.",
        ),
        (
            "BMW",
            2,
            "pesetas",
            ValueError,
            "Las unidades válidas son euro, dolar y libra.",
        ),
        (
            "NVDA",
            0,
            "dolar",
            ValueError,
            "La cantidad de acciones que intentes convertir no puede ser menor o igual que 0.",
        ),
        (1, 10, "euro", TypeError, "La compania debe ser una str."),
        (
            "NVDA",
            "hola",
            "euro",
            TypeError,
            "La cantidad de acciones que pases como parámetro debe ser un int.",
        ),
        ("NVDA", 
            10,
            1,
            TypeError,
            "La unidad de la moneda debe ser una str."
        ),
        (
            "NVDA",
            -1,
            "euro",
            ValueError,
            "La cantidad de acciones que intentes convertir no puede ser menor o igual que 0.",
        ),
        (
            "NVDA",
            1.5,
            "euro",
            TypeError,
            "La cantidad de acciones que pases como parámetro debe ser un int.",
        ),
        (
            "NVDA",
            True,
            "euro",
            TypeError,
            "La cantidad de acciones que pases como parámetro debe ser un int.",
        ),
    ],
)
def test_convertir_acciones_errores(
    compania, cantidad, unidad, excepcion_esperada, mensaje_esperado
):
    with pytest.raises(excepcion_esperada, match=mensaje_esperado):
        convertir_acciones(compania, cantidad, unidad)


# CASOS LIMITE Y NORMALES
@pytest.mark.parametrize(
    "compania, cantidad, unidad, valor_esperado",
    [
        ("nvdA", 10, "EuRO", 1562.0),
        ("sOny", 5, "DOLAr", 132.88),
        ("bMw", 20, "LiBRA", 964.79),
        ("SONY", 1, "libra", 20.05),
        ("nvda", 1000, "LIBRA", 129646.0),
    ],
)
def test_convertir_acciones_validos(compania, cantidad, unidad, valor_esperado):
    resultado_final = convertir_acciones(compania, cantidad, unidad)
    assert resultado_final == valor_esperado
