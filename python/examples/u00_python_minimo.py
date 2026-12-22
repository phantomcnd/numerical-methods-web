# Python mínimo: variables, listas, for, if, while y funciones
# Calculamos el promedio de unas notas y contamos cuántas aprueban


def promedio(numeros):  # una función: recibe datos y devuelve un resultado
    suma = 0  # paso 1: empezar la suma en cero
    for x in numeros:  # paso 2: recorrer la lista, un número por vuelta
        suma = suma + x
    return suma / len(numeros)  # paso 3: dividir entre la cantidad


notas = [14, 9, 17, 11, 8, 16]  # una lista
print("promedio:", round(promedio(notas), 2))

aprobados = 0
for nota in notas:
    if nota >= 11:  # paso 4: decidir con if
        aprobados = aprobados + 1
print("aprobados:", aprobados, "de", len(notas))

capital = 1000  # while: repetir mientras se cumpla una condición
anios = 0
while capital < 2000:
    capital = capital * 1.10  # crece 10 % por año
    anios = anios + 1
print("años para duplicar al 10 %:", anios)
