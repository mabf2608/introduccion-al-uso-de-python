class Tarjeta:
    def __init__(self, titular: str, saldo: int = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):
        if (self.saldo - cantidad) < 0:
            raise ValueError("Saldo insuficiente, operación cancelada.")
        else:
            self.saldo -= cantidad
            print("Pago realizado correctamente.")

    def recibir_ingreso(self, cantidad: float):
        self.saldo += cantidad
        print("Ingreso realizado correctamente.")


class TarjetaCredito(Tarjeta):
    def __init__(
        self,
        titular: str,
        limite_credito: int,
        saldo: int = 0,
        deuda_acumulada: int = 0,
    ):
        super().__init__(titular, saldo)
        self.deuda_acumulada = deuda_acumulada
        self.limite_credito = limite_credito

    def posponer_pago(self, cantidad: float):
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
            self.deuda_acumulada = 0
            print(f"Deuda pagada correctamente, saldo restante: {self.saldo} €.")