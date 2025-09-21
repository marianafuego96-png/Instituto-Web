num1 = float(input("introduce el primer numero:"))
num2 = float(input("introduce el segundo numero:"))
operacion =  input ("introduce la operacion (+, -, *, /): ")
if operacion == '+' :
  resultado = num1 + num2
elif operacion == '-' :
  resultado = num1 - num2
elif operacion == '*' :
  resultado = num1 * num2
elif operacion == '/' :
  resultado = num1 / num2
else:
  resultado = "Operacion invalida"
print(f"El resultado es: {resultado}")

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Error: No se puede dividir por cero")
    return a / b


def pedir_numero(mensaje):
    """Función auxiliar para validar entrada numérica"""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada inválida. Por favor, ingresa un número válido.")


# Script principal
print("=== Calculadora ===")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = input("Elige una opción (1-4): ")

try:
    num1 = pedir_numero("Ingresa el primer número: ")
    num2 = pedir_numero("Ingresa el segundo número: ")

    if opcion == "1":
        print(f"Resultado de la suma: {sumar(num1, num2)}")
    elif opcion == "2":
        print(f"Resultado de la resta: {restar(num1, num2)}")
    elif opcion == "3":
        print(f"Resultado de la multiplicación: {multiplicar(num1, num2)}")
    elif opcion == "4":
        try:
            print(f"Resultado de la división: {dividir(num1, num2)}")
        except ZeroDivisionError as e:
            print(e)
    else:
        print("Opción inválida. Debes elegir entre 1 y 4.")

except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")


