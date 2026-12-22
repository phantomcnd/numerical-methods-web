---
title: Error absoluto, relativo y aproximado
description: Medir qué tan lejos está una aproximación del valor real y decidir cuándo una iteración ya es suficientemente buena.
unidad: u01-error-taylor
orden: 1
borrador: false
idea: El error importa comparado con el tamaño de lo que mides; y cuando no conoces el valor real, comparas cada aproximación con la anterior para saber cuándo parar.
formula: \varepsilon_a = \left| \frac{\text{actual} - \text{anterior}}{\text{actual}} \right| \cdot 100\,\%
codigo: u01_error.py
aplicaciones:
  - misil-patriot
  - raiz-cuadrada-en-software
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: vUnPUFNq2ME
    titulo: "Curso de Métodos Numéricos - Error Absoluto, Relativo y Porcentual"
    canal: "Andrés Mauricio Barragán Sarmiento"
---

## 1. El problema

Mides un puente de 10 000 cm y obtienes 9 999 cm. Mides un remache de 10 cm y obtienes 9 cm. En los dos casos te equivocaste por **1 cm**. ¿Las dos mediciones son igual de buenas?

Segunda pregunta: casi todos los métodos de este curso (bisección, Newton, Gauss-Seidel, las series) **repiten** un cálculo y cada vez se acercan más a la respuesta. Pero si no conocemos la respuesta real, ¿cómo sabemos cuándo parar?

## 2. La idea en una frase

El error importa comparado con el tamaño de lo que mides; y cuando no conoces el valor real, comparas cada aproximación con la anterior para saber cuándo parar.

## 3. Analogía

Equivocarte por 1 sol en la cuenta de un auto es un error ridículo; equivocarte por 1 sol en el precio de un chicle es enorme. Lo que importa es el error **comparado con el total**.

Y para saber cuándo parar, piensa en afinar una guitarra de oído sin afinador: giras la clavija, escuchas, vuelves a girar. Cuando el sonido ya casi no cambia entre un ajuste y el siguiente, te detienes. No sabes la nota "perfecta", pero sabes que ya no estás mejorando.

## 4. Míralo

Mueve el control **Paso**. Calculamos $e^{0.5}$ sumando términos de una serie. La línea punteada es el valor real. Cada punto nuevo se acerca más, y los saltos entre puntos se hacen cada vez más pequeños. En la tabla, la columna **Error aproximado** se calcula **sin conocer** el valor real, y aun así baja junto con el verdadero. En el paso 6 cae por debajo de 0.05 % y paramos.

## 5. A mano

**Parte 1: el puente y el remache.**

| | Valor real | Medido | Error absoluto | Error relativo |
|---|---|---|---|---|
| Puente | 10 000 cm | 9 999 cm | 1 cm | $1/10\,000 = 0.01\,\%$ |
| Remache | 10 cm | 9 cm | 1 cm | $1/10 = 10\,\%$ |

Mismo error absoluto, pero la medición del remache es **mil veces peor**.

**Parte 2: ¿cuándo parar?** Calculamos $e^{0.5}$ con la serie $1 + x + \dfrac{x^2}{2!} + \dfrac{x^3}{3!} + \cdots$ y queremos **3 cifras significativas**.

1. La tolerancia para 3 cifras es $\varepsilon_s = 0.5 \times 10^{2-3}\,\% = 0.05\,\%$.
2. Término 1: suma $= 1$. Aún no hay suma anterior.
3. Término 2: $0.5$. Suma $= 1.5$. Error aproximado: $\left|\dfrac{1.5 - 1}{1.5}\right| \cdot 100 = 33.3\,\%$.
4. Término 3: $\dfrac{0.5^2}{2} = 0.125$. Suma $= 1.625$. Error aproximado: $\left|\dfrac{0.125}{1.625}\right| \cdot 100 = 7.69\,\%$.
5. Seguimos igual:

| Términos | Suma | Error aproximado | ¿Menor que 0.05 %? |
|---|---|---|---|
| 4 | 1.645833 | 1.27 % | No |
| 5 | 1.648438 | 0.158 % | No |
| 6 | 1.648698 | 0.0158 % | **Sí: paramos** |

El valor real es $e^{0.5} = 1.648721\ldots$ El error verdadero final es 0.0014 %: el criterio funcionó sin conocer la respuesta.

## 6. La fórmula

**Error verdadero** (cuando conoces el valor real):

$$
\begin{aligned}
E_t &= |\text{real} - \text{aproximado}| \\
\varepsilon_t &= \frac{|\text{real} - \text{aproximado}|}{|\text{real}|} \cdot 100\,\%
\end{aligned}
$$

**Error aproximado** (cuando no lo conoces, que es lo normal):

$$
\varepsilon_a = \left| \frac{\text{actual} - \text{anterior}}{\text{actual}} \right| \cdot 100\,\%
$$

**Criterio de parada:** detenerse cuando $\varepsilon_a < \varepsilon_s$. Para garantizar $n$ cifras significativas:

$$
\varepsilon_s = 0.5 \times 10^{2-n}\,\%
$$

- $E_t$: error absoluto, en las mismas unidades del dato (cm, °C, soles).
- $\varepsilon_t$ y $\varepsilon_a$: errores relativos, en porcentaje, sin unidades.
- $n$: cuántas cifras significativas quieres.

## 7. El código mínimo

`errores` calcula el error absoluto (*paso 1*) y el relativo (*paso 2*). En `serie_exp`, la línea *paso 3* calcula el error aproximado comparando la suma nueva con la anterior y la línea *paso 4* es el criterio de parada: `n > 1` evita parar en el primer término, cuando todavía no hay con qué comparar.

## 8. Pruébalo

Ejecuta el código y compara con la tabla de la sección 5. Después cambia el `3` de `serie_exp(0.5, 3)` por `6`. ¿Cuántos términos hacen falta ahora? Prueba también con `serie_exp(5, 3)`: ¿por qué necesita muchos más términos?

## 9. ¿Cuándo falla?

- **Valor real igual a cero.** El error relativo divide entre el valor real (o la aproximación actual). Si es 0 o casi 0, el porcentaje se dispara o no existe. En ese caso se usa el error absoluto.
- **Avance lento no es llegada.** Si un método se mueve muy despacio, dos aproximaciones seguidas pueden parecerse mucho aunque las dos estén lejos de la respuesta. El error aproximado sería pequeño, pero engañoso.
- **Error común:** olvidar un límite de iteraciones. Si el método nunca converge, un criterio basado solo en $\varepsilon_a$ hace que el programa no termine nunca.

## 10. En el software real

- **Misil Patriot (1991):** el sistema contaba el tiempo en décimas de segundo con un número binario de pocos bits. El error por cada décima era diminuto, pero tras 100 horas encendido sumaba 0.34 segundos: suficiente para fallar la intercepción de un misil.
- **Raíces cuadradas en librerías:** las funciones como `sqrt` repiten Newton-Raphson y se detienen cuando el cambio entre iteraciones es menor que la precisión del número: es el criterio $\varepsilon_a < \varepsilon_s$.
- **Todo método iterativo:** `scipy.optimize` y otros piden parámetros como `xtol` o `rtol`; son exactamente las tolerancias de esta lección.

## 11. Compáralo

| | Error verdadero | Error aproximado |
|---|---|---|
| ¿Necesita el valor real? | Sí | No |
| Se calcula con | Real y aproximado | Aproximación actual y anterior |
| Uso típico | Probar un método con un problema conocido | Decidir cuándo parar en la práctica |

| | Error absoluto | Error relativo |
|---|---|---|
| Unidades | Las del dato | Ninguna (porcentaje) |
| Sirve para comparar | Mediciones del mismo tamaño | Cualquier par de mediciones |

## 12. Practica y resume

**Resumen:** el error absoluto dice cuánto te equivocaste; el relativo, cuánto comparado con el tamaño del valor. Como casi nunca conocemos el valor real, los métodos iterativos usan el error aproximado (comparar con la iteración anterior) y paran cuando baja de $\varepsilon_s = 0.5 \times 10^{2-n}\,\%$.

**Autoevaluación**
1. Un termómetro marca 99 °C cuando el agua hierve a 100 °C. ¿Cuál es el error absoluto y el relativo?
2. ¿Qué tolerancia $\varepsilon_s$ necesitas para 4 cifras significativas?
3. Calcula el error aproximado entre las sumas 1.645833 y 1.648438. ¿Coincide con la tabla?
