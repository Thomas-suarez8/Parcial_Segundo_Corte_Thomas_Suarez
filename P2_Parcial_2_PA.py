# Ejercicio 2: Polinomio de Taylor para la funcion exponencial

import math

def exp_taylor(x, n):
    suma = 0
    for i in range(n + 1):
        termino = (x ** i) / factorial(i)
        suma += termino
    return suma

def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado


x = float(input('Ingresa el valor de x: '))
n = int(input('Ingresa el numero de terminos para (n): '))

if n >= 0:
    aproximacion = exp_taylor(x, n)
    real = math.exp(x)
    print('Aproximacion:', aproximacion)
    print('Valor real:', real)
else:
    print('ERROR: n debe ser positivo.')


