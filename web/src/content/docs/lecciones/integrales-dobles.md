---
title: Integrales dobles
description: Calcular volúmenes bajo una superficie sobre un rectángulo, integrando primero en una dirección y luego en la otra.
unidad: u05-integracion
orden: 5
borrador: false
idea: Corta el volumen en rebanadas, calcula el área de cada rebanada con una regla de una variable y después integra esas áreas.
formula: \iint_R f(x, y)\,dA = \int_a^b \left[\int_c^d f(x, y)\,dy\right] dx
codigo: u05_integral_doble.py
aplicaciones:
  - movimiento-de-tierras
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: E8XmJtKITO8
    titulo: "Integrales Dobles. Parte 1"
    canal: "Academatica"
---

## 1. El problema

Para construir una cancha hay que retirar una loma de un terreno cuadrado de 1 hm × 1 hm (100 m × 100 m). La altura de la loma, en hm, es $z = e^{-(x^2 + y^2)}$: máxima en la esquina $(0, 0)$ y bajando hacia los otros bordes. ¿Cuánta tierra hay que mover?

El volumen bajo una superficie es una **integral doble**. Ya sabemos calcular áreas bajo curvas con el [trapecio](../trapecio/); ahora la "curva" es una superficie y el área se vuelve un volumen.

## 2. La idea en una frase

Corta el volumen en rebanadas, calcula el área de cada rebanada con una regla de una variable y después integra esas áreas.

## 3. Analogía

Para saber el volumen de un pan de molde con forma irregular, lo cortas en **rebanadas**. Cada rebanada es casi plana: mides su área (eso es una integral de una variable) y la multiplicas por su grosor. Sumar todas las rebanadas da el volumen del pan. Una integral doble es exactamente eso: integrar las áreas de las rebanadas.

## 4. Míralo

El gráfico no puede mostrar la loma en 3D, pero sí las **rebanadas**. Cada punto es el área de un corte de la loma a la distancia $x$, calculada con el trapecio en la dirección $y$. La línea gruesa une esas áreas, y el área bajo ella (otro trapecio, ahora en $x$) es el volumen.

Mueve el control **Paso**: con más tramos por lado, las áreas de los cortes se acercan a la curva punteada (las áreas exactas) y el volumen mejora. Pero ojo con la columna "alturas usadas": se multiplican **al cuadrado**.

## 5. A mano

Con 2 tramos por lado ($h = 0.5$), medimos la altura en una cuadrícula de $3 \times 3$:

| | $y = 0$ | $y = 0.5$ | $y = 1$ |
|---|---|---|---|
| $x = 0$ | 1 | 0.7788 | 0.3679 |
| $x = 0.5$ | 0.7788 | 0.6065 | 0.2865 |
| $x = 1$ | 0.3679 | 0.2865 | 0.1353 |

**Paso 1**, el área de cada corte (cada fila), con el trapecio en $y$:

$$
\begin{aligned}
A(0) &= 0.5\left[\tfrac{1}{2} + 0.7788 + \tfrac{0.3679}{2}\right] = 0.7314\\
A(0.5) &= 0.5\left[\tfrac{0.7788}{2} + 0.6065 + \tfrac{0.2865}{2}\right] = 0.5696\\
A(1) &= 0.5\left[\tfrac{0.3679}{2} + 0.2865 + \tfrac{0.1353}{2}\right] = 0.2691
\end{aligned}
$$

**Paso 2**, integrar esas áreas a lo largo de $x$, otra vez con el trapecio:

$$
V \approx 0.5\left[\tfrac{0.7314}{2} + 0.5696 + \tfrac{0.2691}{2}\right] = 0.5349 \text{ hm}^3
$$

El volumen exacto es $0.5577$ hm³ (es decir, unos $557\,700$ m³). Con 16 tramos por lado el resultado es $0.5574$.

**Los pesos en la cuadrícula.** Si juntas los dos pasos, cada altura queda multiplicada por $\frac{h^2}{4}$ y por un peso: $1$ en las esquinas, $2$ en los bordes y $4$ en el interior.

$$
\begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 1 \end{bmatrix}
$$

## 6. La fórmula

$$
\iint_R f(x, y)\,dA = \int_a^b \underbrace{\left[\int_c^d f(x, y)\,dy\right]}_{A(x):\ \text{área del corte}} dx
$$

- $R = [a, b] \times [c, d]$: el rectángulo de la base. $dA$: un pedacito de área.
- $A(x)$: el área del corte en la posición $x$. Se calcula con cualquier regla de una variable.
- El orden no importa: también se puede cortar primero en $x$ y después integrar en $y$.
- Se puede usar una regla distinta en cada dirección (por ejemplo, Simpson en $x$ y trapecio en $y$). El error del trapecio doble sigue siendo proporcional a $h^2$.

## 7. El código mínimo

La función `trapecio` es la de la [primera lección](../trapecio/). `integral_doble` define el área de un corte en la posición `x`, integrando en `y` (paso 1), y luego integra esos cortes en `x` (paso 2). Es la misma regla usada dos veces, una **dentro** de la otra.

## 8. Pruébalo

Pulsa **Ejecutar**: con 2 tramos sale $0.5349$ y con 16, $0.5574$. Prueba con 4 y con 8 tramos: ¿el error ($0.5577 -$ resultado) se divide por 4 cada vez que duplicas los tramos, como en el trapecio simple? Cuenta también cuántas veces se evalúa la altura con 16 tramos por lado.

## 9. ¿Cuándo falla?

- **El costo crece muy rápido.** Con $n$ tramos por lado hay $(n + 1)^2$ alturas: 289 con 16 tramos. En 3 dimensiones serían $(n + 1)^3$, y en 10 dimensiones, con solo 10 tramos por lado, ¡más de 25 mil millones! Esto se llama la "maldición de la dimensión". Para muchas dimensiones se usa el método de **Monte Carlo** (puntos al azar).
- **Regiones que no son rectángulos** (un terreno circular, por ejemplo) necesitan que los límites de $y$ dependan de $x$, o rellenar con ceros fuera de la región, lo que agrega error en el borde.
- **Superficies con saltos** (un muro en medio del terreno) arruinan la precisión cerca del salto, igual que en una dimensión.

## 10. En el software real

- **Topografía**: el "método de la cuadrícula" para calcular cuánta tierra cortar o rellenar en una obra es esta misma integral doble con trapecios, a partir de alturas medidas en una malla.
- **SciPy**: `scipy.integrate.dblquad(f, a, b, c, d)` calcula integrales dobles con reglas adaptativas (y espera la función como `f(y, x)`, con el orden invertido).

## 11. Compáralo

| | Integral simple | Integral doble |
|---|---|---|
| Mide | Área bajo una curva | Volumen bajo una superficie |
| Datos | Una fila de valores | Una cuadrícula de valores |
| Puntos con $n$ tramos | $n + 1$ | $(n + 1)^2$ |
| Pesos del trapecio | $\frac{1}{2}, 1, \dots, 1, \frac{1}{2}$ | Esquinas 1, bordes 2, interior 4 (por $\frac{h^2}{4}$) |
| Cálculo | Una regla | La misma regla, una dentro de otra |

## 12. Practica y resume

**Resumen:** una integral doble sobre un rectángulo se calcula cortando en rebanadas: primero el área de cada corte, con una regla de una variable, y después la integral de esas áreas. Con el trapecio en ambas direcciones, cada altura de la cuadrícula pesa 1, 2 o 4. Funciona muy bien en 2 o 3 dimensiones, pero el número de puntos crece como una potencia de la dimensión.

**Autoevaluación**
1. Calcula $\iint (x + y)\,dA$ en $[0, 2] \times [0, 2]$ con 1 tramo por lado. ¿Es exacto? ¿Por qué?
2. ¿Cuántas alturas necesitas con 10 tramos por lado en 2 dimensiones? ¿Y en 3?
3. Un terreno tiene forma de triángulo. ¿Cómo adaptarías el método?
