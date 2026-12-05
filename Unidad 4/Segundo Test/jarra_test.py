import pytest  # type: ignore
from Jarra import *

# Casos que debemos comprobar:
# - Caso "feliz" = cuando la función funciona según lo esperado, un caso normal
# - Casos límite = cuando la función funciona pero está al borde de fallar
# - Errores = que se lanzan los errores adecuados
# python -m pytest


# TEST JARRA
def test_capacidad_error_menor_que_0():
    with pytest.raises(ValueError):
        jarra = Jarra(-2)  # noqa: F841
