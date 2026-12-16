class Tarjeta:
    def __init__(self, titular: str, saldo: float = 0.0):
        if not isinstance(titular, str):
            raise(TypeError("El tipo del titular tiene que ser str."))
        if not isinstance(saldo, float):
            raise(TypeError("El tipo del saldo tiene que ser float."))
        if saldo < 0.0:
            raise(ValueError("El saldo no puede ser menor que 0.0."))
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):
        if not isinstance(cantidad, float):
            raise(TypeError("El tipo de cantidad tiene que ser float."))
        if cantidad < 0.0:
            raise(ValueError("La cantidad no puede ser menor que 0.0."))
        if self.saldo < cantidad:
            raise ValueError("Saldo insuficiente, operación cancelada.")
        else:
            self.saldo -= cantidad
            print("Pago realizado correctamente.")

    def recibir_ingreso(self, cantidad: float):
        if not isinstance(cantidad, float):
            raise(TypeError("El tipo de cantidad tiene que ser float."))
        if cantidad < 0.0:
            raise(ValueError("La cantidad no puede ser menor que 0.0."))
        self.saldo += cantidad
        print("Ingreso realizado correctamente.")


class TarjetaCredito(Tarjeta):
    def __init__(
        self,
        titular: str,
        limite_credito: float,
        saldo: float = 0.0,
        deuda_acumulada: float = 0.0,
    ):
        super().__init__(titular, saldo)

        if not isinstance(limite_credito, float):
            raise TypeError("El limite de credito tiene que ser float.")
        if not isinstance(deuda_acumulada, float):
            raise TypeError("La deuda acumulada tiene que ser float.")
        if limite_credito < 0.0:
            raise ValueError("El limite de credito no puede ser menor que 0.0.")
        if deuda_acumulada < 0.0:
            raise ValueError("La deuda acumulada no puede ser menor que 0.0.")
        if deuda_acumulada > limite_credito:
            raise ValueError("La deuda acumulada no puede superar el limite de credito.")

        self.deuda_acumulada = deuda_acumulada
        self.limite_credito = limite_credito

    def posponer_pago(self, cantidad: float):
        if not isinstance(cantidad, float):
            raise(TypeError("El tipo de cantidad tiene que ser float."))
        if cantidad < 0.0:
            raise(ValueError("La cantidad no puede ser menor que 0.0."))
        if (self.deuda_acumulada + cantidad) > self.limite_credito:
            raise ValueError("No se puede posponer el pago, limite de crédito alcanzado.")
        else:
            self.deuda_acumulada += cantidad
            print(f"Pago pospuesto correctamente deuda total: {self.deuda_acumulada} €.")
    
    def pagar_deudas(self):
        if self.deuda_acumulada > self.saldo:
            raise ValueError("Saldo insuficiente para pagar la deuda.")
        else:
            self.saldo -= self.deuda_acumulada
            self.deuda_acumulada = 0.0
            print(f"Deuda pagada correctamente, saldo restante: {self.saldo} €.")