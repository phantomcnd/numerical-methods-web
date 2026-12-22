---
title: Cómo leer la notación matemática
description: Qué significan los subíndices, Σ, Δ y las barras de valor absoluto, y cómo se escriben en Python.
unidad: u00-nivelacion
orden: 7
borrador: false
idea: Los símbolos matemáticos son abreviaturas de instrucciones; un subíndice es una posición en una lista, Σ es un for que suma, Δ es una resta entre vecinos y |x| es una distancia.
formula: \sum_{i=0}^{n-1} x_i, \qquad \Delta x_i = x_{i+1} - x_i, \qquad |x|
codigo: u00_notacion.py
aplicaciones:
  - formulas-de-hoja-de-calculo
  - medidores-de-energia
referencias:
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: LB7hCjiHm7k
    titulo: "Sumatoria - Notación Sigma | Aplicando propiedades Ejemplo 1"
    canal: "Matemáticas profe Alex"
---

## 1. El problema

Abres un libro de métodos numéricos y encuentras algo así:

$$
\begin{aligned}
\varepsilon_a &= \left| \frac{x_{i+1} - x_i}{x_{i+1}} \right| \\
S_r &= \sum_{i=1}^{n} (y_i - a_0 - a_1 x_i)^2
\end{aligned}
$$

Parece otro idioma. Pero cada símbolo es solo una abreviatura de algo que ya sabes hacer: buscar en una lista, restar, sumar, quitar el signo. Esta lección es el diccionario.

## 2. La idea en una frase

Los símbolos matemáticos son abreviaturas de instrucciones: un **subíndice** es una posición en una lista, **Σ** es un `for` que suma, **Δ** es una resta entre vecinos y **|x|** es una distancia.

## 3. Analogía

Es como los íconos de un tablero de auto: un dibujo pequeño reemplaza una frase larga ("nivel de gasolina bajo"). Al principio hay que aprender qué significa cada uno; después se leen de un vistazo.

## 4. Míralo

Mueve el control **Paso**. Los puntos son temperaturas de cinco días: $x_0, x_1, \dots, x_4$. En cada paso se dibuja un **Δ**: la diferencia entre un día y el siguiente. Si sube, Δ es positivo; si baja, negativo. La tabla muestra también $|\Delta x_i|$: el tamaño del cambio sin importar si fue subida o bajada.

## 5. A mano

Temperaturas de cinco días: 18, 21, 19, 24, 22.

**Paso 1. Subíndices.** Cada dato se nombra con su posición: $x_0 = 18$, $x_1 = 21$, $x_2 = 19$, $x_3 = 24$, $x_4 = 22$. En Python, `x[2]` es 19. ($x_i$ significa "el dato número $i$", para cualquier $i$.)

**Paso 2. Sumatoria Σ.** $\displaystyle\sum_{i=0}^{4} x_i$ se lee "suma de $x_i$ para $i$ desde 0 hasta 4":

$$
\begin{aligned}
\sum_{i=0}^{4} x_i &= 18 + 21 + 19 + 24 + 22 \\
&= 104
\end{aligned}
$$

**Paso 3. Delta Δ.** $\Delta x_i = x_{i+1} - x_i$ es "el siguiente menos el actual":

| $i$ | $x_{i+1} - x_i$ | $\Delta x_i$ |
|---|---|---|
| 0 | $21 - 18$ | 3 |
| 1 | $19 - 21$ | $-2$ |
| 2 | $24 - 19$ | 5 |
| 3 | $22 - 24$ | $-2$ |

**Paso 4. Valor absoluto $|x|$.** Quita el signo: $|-2| = 2$, $|5| = 5$. Es la **distancia** al cero. El mayor cambio de temperatura fue $|\Delta x_2| = 5$ grados.

## 6. La fórmula

$$
\begin{gathered}
\sum_{i=0}^{n-1} x_i \\
\Delta x_i = x_{i+1} - x_i \\
|x|
\end{gathered}
$$

El diccionario completo, con su traducción a Python:

| Símbolo | Se lee | Significa | En Python |
|---|---|---|---|
| $x_i$ | "x sub i" | El dato en la posición $i$ | `x[i]` |
| $\sum_{i=0}^{n-1} x_i$ | "sumatoria" | Sumar todos los $x_i$ | `sum(x)` o un `for` |
| $\Delta x$ | "delta x" | Diferencia o cambio | `x[i + 1] - x[i]` |
| $\lvert x \rvert$ | "valor absoluto" | Distancia al cero, sin signo | `abs(x)` |
| $x^{(k)}$ | "x en la iteración k" | El valor después de $k$ repeticiones | una variable que se actualiza en un bucle |
| $\approx$ | "aproximadamente" | Casi igual | `abs(a - b) < tolerancia` |
| $f'(x)$ | "f prima" | Derivada | ver [derivada intuitiva](../derivada-intuitiva/) |
| $\int_a^b$ | "integral de a a b" | Área bajo la curva | ver [integral intuitiva](../integral-intuitiva/) |
| $\bar{x}$ | "x barra" | Promedio | `sum(x) / len(x)` |

Con el diccionario, la fórmula de la sección 1 se lee: "$\varepsilon_a$ es la distancia entre el valor nuevo y el anterior, dividida entre el nuevo" y "$S_r$ es la suma, para cada dato, de la diferencia al cuadrado entre $y_i$ y la recta".

## 7. El código mínimo

Cada línea marcada traduce un símbolo: *paso 1* lee un subíndice con `temperaturas[2]`, *paso 2* es la Σ hecha con un `for` que acumula, *paso 3* calcula cada Δ restando vecinos y *paso 4* aplica `abs` para el valor absoluto.

## 8. Pruébalo

Ejecuta el código. Después agrega una línea que calcule el promedio $\bar{x} = \dfrac{1}{n}\sum x_i$ usando la variable `suma`. Luego calcula $\displaystyle\sum_{i=1}^{5} i^2 = 1 + 4 + 9 + 16 + 25$ con un `for` sobre `range(1, 6)`. ¿Da 55?

## 9. ¿Cuándo falla?

- **¿Desde 0 o desde 1?** Los libros suelen numerar desde 1 ($x_1, \dots, x_n$) y Python desde 0 (`x[0]`, …, `x[n-1]`). Mira siempre los límites de la Σ.
- **El último $\Delta$:** con 5 datos hay solo 4 diferencias. Si el `for` llega hasta el último dato, `x[i + 1]` no existe y aparece `IndexError`.
- **Confundir $|x|$ con paréntesis:** $|{-3} + 1| = 2$, pero $|{-3}| + 1 = 4$. Las barras encierran todo lo que está dentro.
- **Δ no siempre es "siguiente menos actual":** en algunos libros es "actual menos anterior". Revisa la definición en cada fórmula.

## 10. En el software real

- **Hojas de cálculo:** `=SUMA(A1:A5)` es una Σ, `=ABS(B2)` es un valor absoluto y `=A2-A1` arrastrado hacia abajo calcula todas las Δ de una columna.
- **Medidores de energía:** el consumo del mes es una Σ de potencia × Δt sobre todas las mediciones.
- **Programación en general:** cada vez que lees una fórmula con Σ en un artículo, su código es un `for` que acumula en una variable.

## 11. Compáralo

| Notación | Forma larga |
|---|---|
| $\sum_{i=1}^{3} i^2$ | $1^2 + 2^2 + 3^2 = 14$ |
| $\Delta x_0$ con $x = (5, 8)$ | $8 - 5 = 3$ |
| $\lvert -7 \rvert$ | $7$ |
| $\bar{x}$ de $(2, 4, 6)$ | $(2 + 4 + 6)/3 = 4$ |

## 12. Practica y resume

**Resumen:** un subíndice indica la posición de un dato; Σ suma una lista de términos (un `for` que acumula); Δ es la diferencia entre valores vecinos; y $|x|$ es la distancia al cero, sin signo. Con ese diccionario se pueden leer casi todas las fórmulas del curso.

**Autoevaluación**
1. Calcula $\displaystyle\sum_{i=1}^{4} 2i$.
2. Si $x = (10, 7, 12)$, ¿cuánto valen $\Delta x_0$, $\Delta x_1$ y $|\Delta x_0|$?
3. Traduce a palabras: $\bar{y} = \dfrac{1}{n}\displaystyle\sum_{i=1}^{n} y_i$.
