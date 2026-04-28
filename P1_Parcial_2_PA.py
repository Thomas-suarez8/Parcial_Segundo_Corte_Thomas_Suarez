# Ejercicio 1: Algoritmo de Euclides

def mcd(a, b):
    while b != 0:
        residuo = a % b
        a = b
        b = residuo
    return a

a = int(input('Ingresa un numero entero positivo: '))
b = int(input('Ingresa otro numero entero positivo: '))

if a > 0 and b > 0:
    print('El MCD es: ', mcd(a, b))
else:
    print('Error: Los numeros deben ser positivos.')


