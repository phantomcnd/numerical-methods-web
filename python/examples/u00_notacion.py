# Notación matemática en Python: subíndices, Σ, Δ y valor absoluto
temperaturas = [18, 21, 19, 24, 22]  # x_0, x_1, ..., x_4

print("x_2 =", temperaturas[2])  # paso 1: subíndice = posición en la lista (desde 0)

suma = 0
for x in temperaturas:  # paso 2: Σ x_i es un for que acumula
    suma = suma + x
print("Σ x_i =", suma)

cambios = []
for i in range(len(temperaturas) - 1):  # paso 3: Δx_i = x_(i+1) − x_i
    cambios.append(temperaturas[i + 1] - temperaturas[i])
print("Δx_i =", cambios)

print("|Δx_i| =", [abs(c) for c in cambios])  # paso 4: valor absoluto = distancia
print("mayor cambio:", max(abs(c) for c in cambios), "grados")
