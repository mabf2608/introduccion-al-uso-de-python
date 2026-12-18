# Miguel Ángel Bonilla Fernández 2º DAM | Examen pytest

import math


class TrianguloRectangulo:
    def __init__(self, a: float = 1.0, b: float = 1.0):
        if not isinstance(a, float):
            raise (TypeError("El cateto a debe ser de tipo float."))
        if not isinstance(b, float):
            raise (TypeError("El cateto b debe ser de tipo float."))
        if a <= 0.0:
            raise (ValueError("El valor del cateto a tiene que ser mayor que 0.0 ."))
        if b <= 0.0:
            raise (ValueError("El valor del cateto b tiene que ser mayor que 0.0 ."))

        self.a = a
        self.b = b

    def calcular_hipotenusa(self) -> float:
        a = self.a * self.a
        b = self.b * self.b
        return round(math.sqrt(a + b), 2)

    def calcular_area(self) -> float:
        return round(((self.a * self.b) / 2), 2)

    def calcular_perimetro(self) -> float:
        return round((self.a + self.b + self.calcular_hipotenusa()), 2)

    def es_isosceles(self) -> bool:
        return self.a == self.b
