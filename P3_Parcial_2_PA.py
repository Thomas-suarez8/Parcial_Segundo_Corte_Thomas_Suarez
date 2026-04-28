# Ejercicio 3: Ordenamiento Burbuja

def ordenar_burbuja(lista):
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

l = input('Ingrese una lista de numeros: ')
p = l.split()

n = []
for parte in p:
    n.append(int(parte))


ordenar_burbuja(n)
print('Lista ordenada:', n)