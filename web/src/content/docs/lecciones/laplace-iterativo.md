---
title: Ecuación de Laplace (método de Liebmann)
description: Encontrar la temperatura final de una placa repitiendo una regla simple, cada punto es el promedio de sus cuatro vecinos, hasta que nada cambie.
unidad: u07-edp
orden: 3
borrador: false
idea: En el equilibrio, cada punto de la placa vale el promedio de sus cuatro vecinos; se recorre la placa aplicando esa regla una y otra vez hasta que los valores dejan de cambiar.
formula: T_{i,j} = \frac{T_{i-1,j} + T_{i+1,j} + T_{i,j-1} + T_{i,j+1}}{4}
codigo: u07_laplace_iterativo.py
aplicaciones:
  - mapas-de-calor-en-edificios
  - fluidos-en-videojuegos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: T8ibA7EKcv0
    titulo: "8.3.3. Ejemplo del Método de Gauss-Seidel para la Ecuación de Laplace"
    canal: "Alfa Teorema"
---

## 1. El problema

Una placa cuadrada de metal tiene sus cuatro bordes a temperatura fija: arriba **100 °C**, abajo **0 °C**, a la izquierda **75 °C** y a la derecha **50 °C**. Después de mucho tiempo, la temperatura del interior ya no cambia. ¿Cuánto vale en cada punto?

Ahora no hay tiempo de por medio: buscamos el **estado final**. La temperatura depende de dos posiciones, $x$ e $y$, y cumple la **ecuación de Laplace**:

$$
\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} = 0
$$

## 2. La idea en una frase

En el equilibrio, cada punto de la placa vale el promedio de sus cuatro vecinos; se recorre la placa aplicando esa regla una y otra vez hasta que los valores dejan de cambiar.

## 3. Analogía

Imagina una cama elástica sujeta a un marco con partes más altas y otras más bajas. La tela queda tensa y cada punto queda a la altura promedio de lo que lo rodea: sin picos ni hoyos en el medio. La ecuación de Laplace describe exactamente esa "superficie lo más lisa posible".

El método de Liebmann es como acomodar la tela a mano: tocas un punto y lo pones a la altura promedio de sus vecinos, luego el siguiente, y repites hasta que ya no hace falta mover nada.

## 4. Míralo

La gráfica muestra la **columna central** de la placa: la posición 0 es el borde de abajo (0 °C), la 4 es el borde de arriba (100 °C) y los puntos 1, 2 y 3 son las temperaturas interiores. Mueve el control **Barrido**: al principio el interior está a 0 °C, y en cada barrido sube hacia la línea punteada, que es la solución final. Mira la columna **Mayor cambio**: se achica en cada barrido (46.48 → 19.82 → 10.74 …) hasta quedar por debajo de la tolerancia.

## 5. A mano

Dividimos la placa en una malla de $3 \times 3$ puntos interiores. Empezamos con el interior a 0 °C. Recorremos los puntos fila por fila, de izquierda a derecha, y **usamos cada valor nuevo enseguida**.

**Barrido 1, fila de arriba:**

1. Punto de la esquina superior izquierda. Sus vecinos: arriba 100 (borde), izquierda 75 (borde), derecha 0, abajo 0. Promedio: $(100 + 75 + 0 + 0)/4 = 43.75$.
2. Punto del centro de arriba. Vecinos: arriba 100, izquierda **43.75** (¡el valor nuevo!), derecha 0, abajo 0. Promedio: $(100 + 43.75 + 0 + 0)/4 = 35.94$.
3. Punto de la esquina superior derecha. Vecinos: arriba 100, izquierda 35.94, derecha 50 (borde), abajo 0. Promedio: $(100 + 35.94 + 50 + 0)/4 = 46.48$.

**Barrido 1, fila del medio** (ahora el vecino de arriba ya tiene valor):

- Izquierda: $(43.75 + 75 + 0 + 0)/4 = 29.69$
- Centro: $(35.94 + 29.69 + 0 + 0)/4 = 16.41$

Seguimos así con el resto de la placa y repetimos barridos. El **mayor cambio** del primer barrido fue 46.48 °C (el punto que pasó de 0 a 46.48). Paramos cuando el mayor cambio de un barrido es menor que la tolerancia, $0.0001$. Eso ocurre en el barrido 20:

| | Izquierda | Centro | Derecha |
|---|---|---|---|
| Fila de arriba | 78.57 | 76.12 | 69.64 |
| Fila del medio | 63.17 | 56.25 | 52.46 |
| Fila de abajo | 42.86 | 33.26 | 33.93 |

**Comprobación:** el punto central debe ser el promedio de sus vecinos: $(76.12 + 33.26 + 63.17 + 52.46)/4 = 56.25$. ✓

## 6. La fórmula

$$
T_{i,j} = \frac{T_{i-1,j} + T_{i+1,j} + T_{i,j-1} + T_{i,j+1}}{4}
$$

- $T_{i,j}$: temperatura del punto en la fila $i$ y la columna $j$.
- $T_{i-1,j}$ y $T_{i+1,j}$: vecinos de arriba y de abajo.
- $T_{i,j-1}$ y $T_{i,j+1}$: vecinos de la izquierda y de la derecha.

Sale de reemplazar cada segunda derivada de la ecuación de Laplace por su diferencia central ([diferenciación numérica](../diferenciacion-numerica/)) con la misma separación en $x$ y en $y$. Al despejar el punto central, queda el promedio.

Aplicar la fórmula usando los valores nuevos enseguida es el método de [Gauss-Seidel](../gauss-seidel/) de la Unidad 3; aplicado a placas se le llama **método de Liebmann**.

## 7. El código mínimo

`placa` arma la malla con los bordes fijos y el interior a 0. En `liebmann`, la línea *paso 2* calcula el promedio de los cuatro vecinos y la línea *paso 3* guarda el valor nuevo **en la misma malla**, para que el siguiente punto ya lo use. La variable `cambio` guarda el mayor cambio del barrido y decide cuándo parar.

## 8. Pruébalo

Ejecuta el código y compara con la tabla de la sección 5. Después cambia la tolerancia `0.0001` por `1`: el método se detiene en el barrido 7 y la fila del medio queda en 62.5 · 55.58 · 52.12. ¿Cuántos decimales se pierden? Prueba también a cambiar los bordes, por ejemplo todos a 20 °C: ¿qué esperas que pase en el interior?

## 9. ¿Cuándo falla?

- **Con mallas finas se vuelve lento.** Con $3 \times 3$ puntos bastan 20 barridos; con $9 \times 9$ hacen falta 114, y con $19 \times 19$, 403. Cada barrido además cuesta más. Por eso existen variantes más rápidas como la **sobrerrelajación** (SOR), que exagera un poco cada cambio, o los métodos *multigrid*.
- **La tolerancia no es el error.** Que un barrido cambie menos de 0.0001 no garantiza que el resultado tenga ese error; solo indica que el método casi dejó de moverse.
- **Error común:** recorrer la placa incluyendo los bordes. Los bordes son datos fijos: si se promedian, el problema cambia.

## 10. En el software real

- **Mapas de calor en edificios:** los programas que estiman cómo se reparte la temperatura en un muro o una losa resuelven la ecuación de Laplace en mallas con miles de puntos.
- **Fluidos en videojuegos:** para que un fluido no se comprima, los simuladores resuelven en cada fotograma una ecuación de Poisson (Laplace con un término extra) con unas cuantas iteraciones de Gauss-Seidel o Jacobi, como esta lección.
- **Edición de fotos:** la herramienta de "relleno inteligente" que borra un objeto y rellena el hueco suavemente puede plantearse como Laplace: cada píxel del hueco se vuelve el promedio de sus vecinos.

## 11. Compáralo

| | Liebmann (esta lección) | [Como sistema](../laplace-sistema/) |
|---|---|---|
| Idea | Repetir promedios hasta que nada cambie | Escribir todas las ecuaciones y resolverlas juntas |
| Memoria | Solo la malla | Una matriz de $n^2 \times n^2$ |
| Resultado | Aproximado (según la tolerancia) | Exacto salvo redondeo |
| Mallas grandes | Funciona, aunque lento | La matriz crece muy rápido |

## 12. Practica y resume

**Resumen:** en una placa en equilibrio, cada punto vale el promedio de sus cuatro vecinos. El método de Liebmann recorre la placa aplicando esa regla, usando cada valor nuevo enseguida, hasta que el mayor cambio de un barrido es menor que la tolerancia.

**Autoevaluación**
1. Si los cuatro bordes de una placa están a 30 °C, ¿cuánto vale cada punto del interior al final? ¿Por qué?
2. Calcula el tercer punto de la fila del medio en el barrido 1 (vecinos: arriba 46.48, izquierda 16.41, derecha 50, abajo 0).
3. ¿Qué cambiaría si cada punto usara solo los valores del barrido anterior? ¿Qué método de la Unidad 3 sería?
