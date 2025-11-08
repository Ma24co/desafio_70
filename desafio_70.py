
#codigo de raiz cuadrada#
import math

# Definición de la excepción personalizada
class NegativeNumberError(Exception):
    def __init__(self, message="No se puede calcular la raíz cuadrada de un número negativo."):
        super().__init__(message)

# Programa principal
while True:
    try:
        numero = float(input(" Ingresa un número para calcular su raíz cuadrada: "))

        if numero < 0:
            raise NegativeNumberError()

        raiz = math.sqrt(numero)
        print(f" La raíz cuadrada de {numero} es {raiz}")
        break  # Salimos del bucle si todo está bien

    except NegativeNumberError as e:
        print(f" Error: {e}")

    except ValueError:
        print(" Error: Entrada inválida. Por favor, ingresa un número válido.")
