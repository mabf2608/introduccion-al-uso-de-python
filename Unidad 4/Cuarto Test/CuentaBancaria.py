class CuentaBancaria:
    def __init__(self, titular, saldo = 0.0):
        if not isinstance(saldo, float) or isinstance(saldo, bool):
            raise TypeError("El saldo debe ser un float.")
        if not isinstance(titular, str):
            raise TypeError("El nombre del titular debe ser un str.")
        if saldo < 0:
            raise ValueError("El saldo debe ser igual o superior a cero.")
        self.titular = titular
        self.saldo = saldo

    def depositar (self, cantidad):
        if not isinstance(cantidad, float) or isinstance(cantidad, bool):
            raise TypeError("La cantidad debe ser un float.")
        if cantidad < 0:
            raise ValueError("La cantidad debe ser igual o superior a cero.")
        self.saldo += cantidad

    def retirar (self, cantidad):
        if not isinstance(cantidad, float) or isinstance(cantidad, bool):
            raise TypeError("La cantidad debe ser un float.")
        if cantidad < 0:
            raise ValueError("La cantidad debe ser igual o superior a cero.")
        elif cantidad > self.saldo:
            raise ValueError("La cantidad no puede ser superior al saldo.")
        self.saldo -= cantidad

    def __str__ (self):
        return f"Cuenta de {self.titular} | Saldo = {self.saldo}"