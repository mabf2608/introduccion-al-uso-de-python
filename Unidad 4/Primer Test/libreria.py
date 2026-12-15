def sumatorio(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Solo se aceptan enteros.")
    if n < 0:
        raise ValueError("Introduce un número positivo entero o 0.")
    sumatorio = 0
    for i in range(1, n + 1):
        sumatorio += i
    return sumatorio

def factorial(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Solo se aceptan enteros.")
    if n < 1:
        raise ValueError("Introduce un número positivo entero.")
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    return factorial

print(factorial(1))