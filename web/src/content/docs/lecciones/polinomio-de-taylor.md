---
title: Polinomio de Taylor
description: Aproximar cualquier función suave con un polinomio que copia su valor y sus derivadas en un punto.
unidad: u01-error-taylor
orden: 4
borrador: false
idea: Un polinomio que tiene el mismo valor, la misma pendiente, la misma curvatura (y así sucesivamente) que una función en un punto, se parece mucho a ella cerca de ese punto.
formula: f(x) \approx \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!}\,(x - x_0)^k
codigo: u01_taylor.py
aplicaciones:
  - funciones-en-calculadoras
  - raiz-cuadrada-en-software
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: h5afleBtPAQ
    titulo: "Polinomio de Taylor, ejemplo resuelto"
    canal: "Pablo Borsoi - Mate Tutoriales"
---

## 1. El problema

Una computadora solo sabe sumar, restar, multiplicar y dividir. Entonces, ¿cómo calcula $\cos(1)$, $e^{0.5}$ o $\ln 2$ cuando presionas la tecla en la calculadora?

La respuesta es reemplazar la función por un **polinomio**, que solo necesita esas cuatro operaciones. La pregunta es: ¿qué polinomio se parece a $\cos(x)$, y qué tan bien?

## 2. La idea en una frase

Un polinomio que tiene el mismo valor, la misma pendiente, la misma curvatura (y así sucesivamente) que una función en un punto, se parece mucho a ella cerca de ese punto.

## 3. Analogía

Imagina que describes por teléfono un auto que va por la carretera:

1. "Está en el kilómetro 10" (el valor).
2. "Va a 80 km/h" (la primera derivada).
3. "Está acelerando" (la segunda derivada).

Con solo el dato 1, tu amigo adivina mal dónde estará en un minuto. Con 1 y 2, adivina bastante bien. Con 1, 2 y 3, todavía mejor. Pero para dentro de una hora, ningún dato de *ahora* alcanza: la predicción solo es buena **cerca**.

## 4. Míralo

Mueve el control **Paso**. La línea punteada es $\cos(x)$. El polinomio de **grado 0** es una recta horizontal ($y = 1$). Con **grado 2** ya es una parábola que imita la cima de la curva. Con cada grado más, el polinomio copia a $\cos(x)$ en un tramo más ancho alrededor de 0, pero lejos siempre se escapa. El punto marcado es el valor en $x = \pi/3$, que debería ser 0.5.

## 5. A mano

Aproximamos $\cos(x)$ alrededor de $x_0 = 0$ y la evaluamos en $x = \pi/3 \approx 1.047198$ (sabemos que $\cos(\pi/3) = 0.5$).

**Paso 1. Las derivadas de cos en 0.** Se repiten cada cuatro:

| $k$ | $f^{(k)}(x)$ | $f^{(k)}(0)$ |
|---|---|---|
| 0 | $\cos x$ | 1 |
| 1 | $-\sin x$ | 0 |
| 2 | $-\cos x$ | $-1$ |
| 3 | $\sin x$ | 0 |
| 4 | $\cos x$ | 1 |

**Paso 2. Armar el polinomio.** Cada término es $\dfrac{f^{(k)}(0)}{k!}\,x^k$. Los de potencia impar valen 0:

$$
\cos x \approx 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \frac{x^6}{6!} + \cdots
$$

**Paso 3. Evaluar en $x = \pi/3$.** Necesitamos $x^2 = 1.096623$ y $x^4 = 1.202581$.

1. Grado 0: $1$. Error: $0.5$.
2. Grado 2: $1 - \dfrac{1.096623}{2} = 1 - 0.548311 = 0.451689$. Error: $0.048$.
3. Grado 4: $0.451689 + \dfrac{1.202581}{24} = 0.451689 + 0.050108 = 0.501796$. Error: $0.0018$.

| Grado | Valor en $\pi/3$ | Error |
|---|---|---|
| 0 | 1 | 0.5 |
| 2 | 0.451689 | 0.048 |
| 4 | 0.501796 | 0.0018 |
| 6 | 0.499965 | 0.000035 |
| 8 | 0.500000 | 0.00000043 |

Cada término nuevo gana una o dos cifras correctas.

**Paso 4. Estimar el error sin conocer la respuesta.** El error del grado 4 es, aproximadamente, el primer término que dejamos fuera: $\dfrac{x^6}{6!} = \dfrac{1.318778}{720} = 0.0018$. Coincide con el error real.

## 6. La fórmula

$$
f(x) \approx \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!}\,(x - x_0)^k
$$

- $x_0$: el punto alrededor del cual aproximamos (donde conocemos todo de $f$).
- $f^{(k)}(x_0)$: la derivada número $k$ de $f$ en $x_0$. La derivada 0 es la propia función.
- $k!$: factorial de $k$. Divide para que la derivada número $k$ del polinomio coincida exactamente con la de $f$.
- $n$: el grado del polinomio.

**El error (residuo).** Lo que falta es

$$
R_n = \frac{f^{(n+1)}(\xi)}{(n+1)!}\,(x - x_0)^{n+1}
$$

para algún $\xi$ entre $x_0$ y $x$. Dice dos cosas: el error crece con la distancia $|x - x_0|$ y baja muy rápido con el grado, porque $(n+1)!$ crece enormemente. Este residuo es el **error de truncamiento** de la [lección anterior](../redondeo-y-truncamiento/).

## 7. El código mínimo

En `taylor_cos`, la línea *paso 1* alterna los signos con `(-1) ** k`, la línea *paso 2* calcula solo las potencias pares $x^{2k} / (2k)!$ y la línea *paso 3* las acumula. El bucle final imprime cada grado con su error, como la tabla de la sección 5.

## 8. Pruébalo

Ejecuta el código y compara con la tabla de la sección 5. Después cambia `x = math.pi / 3` por `x = 3 * math.pi` (donde $\cos x = -1$) y el `0.5` del error por `-1`. ¿Qué pasa con 5 términos? Aumenta `range(1, 6)` a `range(1, 16)`: ¿cuántos términos hacen falta lejos de 0?

## 9. ¿Cuándo falla?

- **Lejos del punto $x_0$.** Con $x = 3\pi$, el polinomio de grado 8 da valores enormes en lugar de $-1$. Las librerías reales primero "acercan" $x$ a 0 (por ejemplo, usando que $\cos$ se repite cada $2\pi$) y después aplican el polinomio.
- **Funciones con saltos o esquinas.** $|x|$ no tiene derivada en 0, así que no hay polinomio de Taylor ahí. Taylor necesita funciones suaves.
- **Radio de convergencia.** Algunas series solo funcionan cerca del punto aunque sumes infinitos términos. La serie de $\ln(1 + x)$ alrededor de 0 no sirve para $x > 1$.

## 10. En el software real

- **Funciones en calculadoras y librerías:** `math.cos`, `math.exp` y compañía reducen primero el argumento a un intervalo pequeño y luego evalúan un polinomio de pocos términos (Taylor u otros polinomios todavía mejores, diseñados para minimizar el error máximo).
- **Raíces cuadradas:** Newton-Raphson, que calcula `sqrt` en muchas librerías, nace de cortar el polinomio de Taylor en el término de grado 1.
- **Física y simulación:** los métodos de Euler y Runge-Kutta de la [Unidad 6](../euler/) se construyen copiando el polinomio de Taylor de la solución.

## 11. Compáralo

| | Grado bajo | Grado alto |
|---|---|---|
| Cerca de $x_0$ | Bueno | Excelente |
| Lejos de $x_0$ | Malo | Mejor, pero igual se escapa |
| Costo | Pocas operaciones | Más operaciones |
| Error (residuo) | Grande | Pequeño (por el factorial) |

Comparado con la [interpolación](../lagrange/): Taylor usa mucha información de **un solo punto** (las derivadas); la interpolación usa solo el valor en **muchos puntos**.

## 12. Practica y resume

**Resumen:** el polinomio de Taylor copia el valor y las derivadas de una función en un punto. Cerca de ese punto la aproxima muy bien, y el error, el residuo, es aproximadamente el primer término que se deja fuera. Es la base de cómo las computadoras calculan funciones y de muchos métodos numéricos.

**Autoevaluación**
1. Escribe el polinomio de Taylor de grado 3 de $e^x$ alrededor de 0 (todas sus derivadas en 0 valen 1). Evalúalo en $x = 0.5$ y compáralo con la serie de la [primera lección](../error-absoluto-y-relativo/).
2. Estima el error del grado 2 de $\cos(x)$ en $x = \pi/3$ usando el primer término que falta. ¿Se parece al error real?
3. ¿Por qué el polinomio de Taylor de $\cos(x)$ alrededor de 0 no tiene potencias impares?
