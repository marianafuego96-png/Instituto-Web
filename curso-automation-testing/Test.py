print ("¡Hola Automation Tester!")
# Definir variables y pedir datos por teclado
nombre = input("Nombre")
edad = input("Edad ")
profesion = input("Profesion")
# Mostrar un mensaje personalizado
print(f"Hola {nombre}, tienes {edad} años y trabajas como {profesion}.")
print("Primeros 10 números pares:")

contador = 0  # cuenta cuántos pares llevamos
numero = 1    # empieza desde 1

while contador < 10:  # se repite hasta mostrar 10 pares
    if numero % 2 == 0:  # condición: es par si el resto es 0
        print(numero)
        contador += 1  # sumamos 1 a la cantidad de pares encontrados
    numero += 1
