# Miguel Ángel Bonilla Fernández 2º DAM

from abc import ABC, abstractmethod


class Empleado(ABC):
    def __init__(self, id_empleado: int, nombre: str, salario_base: float = 0):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self) -> float:
        """
            Método abstracto que devuelve un float.
        """

    @abstractmethod
    def obtener_rol(self) -> str:
        """
            Método abstracto que devuelve un str.
        """

    def __str__(self) -> str:
        return f"[{self.id_empleado}] {self.nombre} | Rol: {self.obtener_rol()} | Salario: {self.calcular_salario()}"

    def __gt__(self, empleado: "Empleado") -> bool:
        actual = self.calcular_salario()
        otro = empleado.calcular_salario()

        return actual > otro


class EmpleadoTiempoCompleto(Empleado):
    def __init__(
        self,
        id_empleado: int,
        nombre: str,
        salario_base: float = 0,
        bono_fijo: float = 100,
    ):
        super().__init__(id_empleado, nombre, salario_base)
        self.bono_fijo = bono_fijo

    def calcular_salario(self) -> float:
        return self.salario_base + self.bono_fijo

    def obtener_rol(self) -> str:
        return "Tiempo Completo"


class EmpleadoTiempoParcial(Empleado):
    def __init__(self, id_empleado: int, nombre: str, horas: int, salario_hora: float):
        super().__init__(id_empleado, nombre)
        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self) -> float:
        return self.horas * self.salario_hora

    def obtener_rol(self) -> str:
        return "Tiempo Parcial"

class Gerente(Empleado):
    def __init__(
        self,
        id_empleado: int,
        nombre: str,
        salario_base: float = 0,
        empleados_a_cargo: int = 0,
        comision_por_empleado: float = 0,
    ):
        super().__init__(id_empleado, nombre, salario_base)
        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self) -> float:
        return self.salario_base + (self.empleados_a_cargo * self.comision_por_empleado)

    def obtener_rol(self) -> str:
        return "Gerente"

"""
1. Crea un empleado a tiempo completo con id 1, nombre Pikachu, salario base 1000 y bono fijo de 200
2. Crea un empleado a tiempo parcial con id 2, nombre Charizard, 40 horas trabajadas, 7.5 euros la hora
3. Crea un gerente con id 3, nombre Bulbasaur, salario base 1500, 10 empleados a cargo y 50 euros de comisión por empleado
4. Muestra el salario de los tres empleados
"""

#1
empleado1 = EmpleadoTiempoCompleto(1, "Pikachu", 1000, 200)
#2
empleado2 = EmpleadoTiempoParcial(2, "Charizard", 40, 7.5)
#3
empleado3 = Gerente(3, "Bulbasaur", 1500, 10, 50)

#4
print(empleado1.calcular_salario())
print(empleado2.calcular_salario())
print(empleado3.calcular_salario())

#Pruebas extra
print(empleado1)
print(empleado2)
print(empleado3)

print(empleado3.__gt__(empleado2))