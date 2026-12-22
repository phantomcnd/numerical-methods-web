---
title: Método de la bisección
description: Encontrar la raíz de una función partiendo el intervalo a la mitad una y otra vez.
unidad: u02-raices
orden: 1
borrador: false
idea: Parte el intervalo a la mitad y quédate con la mitad donde la función cambia de signo.
formula: c = \frac{a+b}{2}
codigo: u02_biseccion.py
aplicaciones:
  - git-bisect
  - busqueda-binaria
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: JWh0Wqg6JEg
    titulo: "Método de la Bisección ejemplo 1"
    canal: "Matemáticas Piña (Profe Piña)"
---

## 1. El problema

Tu programa funcionaba hace un mes y hoy falla. Entre esas dos versiones hay 1000 cambios (*commits*). Revisarlos uno por uno tomaría días. ¿Se puede encontrar el cambio culpable en solo 10 pruebas?

En matemáticas pasa lo mismo: tenemos una función $f(x)$ y queremos saber **dónde vale cero**, pero no hay una fórmula para despejar $x$. Por ejemplo, $x^3 + 4x^2 - 10 = 0$.

## 2. La idea en una frase

Parte el intervalo a la mitad y quédate con la mitad donde la función cambia de signo.

## 3. Analogía

Es el juego de adivinar un número del 1 al 100. Si dices 50 y te responden "más alto", ya descartaste la mitad. Dices 75, luego 62… En 7 preguntas como máximo lo encuentras.

## 4. Míralo

Mueve el control **Paso** y observa cómo el intervalo sombreado se encoge. Si $f(a)$ es negativo y $f(b)$ es positivo, la curva **tiene que cruzar el cero** en algún punto entre $a$ y $b$. El punto medio $c$ nos dice en qué mitad está el cruce.

## 5. A mano

Buscamos la raíz de $f(x) = x^3 + 4x^2 - 10$ en el intervalo $[1, 2]$.

**Paso 0.** Comprobamos que hay cambio de signo: $f(1) = -5$ y $f(2) = 14$. Hay una raíz entre 1 y 2.

**Iteración 1**
1. Punto medio: $c = \frac{1 + 2}{2} = 1.5$
2. Evaluamos: $f(1.5) = 2.375$ (positivo)
3. El signo cambia entre $a = 1$ (negativo) y $c = 1.5$ (positivo) → nuevo intervalo $[1, 1.5]$
4. Tamaño del intervalo: $1.5 - 1 = 0.5$

**Iteración 2**
1. $c = \frac{1 + 1.5}{2} = 1.25$
2. $f(1.25) = -1.797$ (negativo)
3. El signo cambia entre $c = 1.25$ y $b = 1.5$ → nuevo intervalo $[1.25, 1.5]$
4. Tamaño: $0.25$

| Iteración | a | c | b | f(c) | tamaño |
|---|---|---|---|---|---|
| 1 | 1 | 1.5 | 2 | 2.375 | 0.5 |
| 2 | 1 | 1.25 | 1.5 | −1.797 | 0.25 |
| 3 | 1.25 | 1.375 | 1.5 | 0.162 | 0.125 |
| 4 | 1.25 | 1.3125 | 1.375 | −0.848 | 0.0625 |

Cada iteración **reduce el intervalo a la mitad**. La raíz está cerca de $1.3652$.

## 6. La fórmula

$$
c = \frac{a+b}{2}
$$

- $a$: extremo izquierdo del intervalo.
- $b$: extremo derecho del intervalo.
- $c$: punto medio, nuestra mejor aproximación actual.

¿Cuántas iteraciones $n$ hacen falta? Después de $n$ pasos el intervalo mide $\frac{b-a}{2^n}$. Para que mida menos que la tolerancia:

$$
n > \frac{\log(b-a) - \log(\text{tolerancia})}{\log 2}
$$

Con $[1, 2]$ y tolerancia $0.001$: $n > 9.97$, es decir, **10 iteraciones**.

## 7. El código mínimo

Cada comentario indica el paso de la sección 5 que hace esa línea.

`f(a) * f(c) < 0` es un truco: el producto de dos números es negativo **solo si tienen signos distintos**.

## 8. Pruébalo

Cambia la función, el intervalo o la tolerancia y pulsa **Ejecutar**. Prueba, por ejemplo, con una tolerancia de `0.000001`: ¿cuánto cambia la raíz?

## 9. ¿Cuándo falla?

- **No hay cambio de signo**: si $f(a)$ y $f(b)$ tienen el mismo signo, el método no puede empezar, aunque haya raíces (por ejemplo, dos raíces dentro del intervalo).
- **Raíces dobles**: en $f(x) = (x-1)^2$ la curva toca el cero sin cruzarlo; nunca hay cambio de signo.
- **Discontinuidades**: en $f(x) = 1/x$ hay cambio de signo en $[-1, 1]$, pero no hay raíz; el método "encuentra" el salto en $x = 0$.

## 10. En el software real

- **`git bisect`**: encuentra el commit que introdujo un error partiendo el historial a la mitad.
- **Búsqueda binaria**: la misma idea para buscar en listas ordenadas e índices de bases de datos.

## 11. Compáralo

| | Bisección | Newton-Raphson |
|---|---|---|
| ¿Siempre converge? | Sí, si hay cambio de signo | No, puede alejarse |
| Velocidad | Lenta (1 bit por iteración) | Muy rápida cerca de la raíz |
| ¿Necesita la derivada? | No | Sí |

Por eso a veces se combinan: la bisección para acercarse con seguridad y Newton para terminar rápido.

¿Y si en lugar de partir por la mitad usamos cuánto vale $f$ en los extremos? Eso es la [falsa posición](../falsa-posicion/). Más adelante en la unidad: [punto fijo](../punto-fijo/), [Newton-Raphson](../newton-raphson/) y [secante](../secante/).

## 12. Practica y resume

**Resumen:** si $f$ cambia de signo en $[a, b]$, partir el intervalo a la mitad y quedarse con la mitad que conserva el cambio de signo siempre encuentra la raíz. Es lento pero seguro.

**Autoevaluación**
1. ¿Por qué $f(a) \cdot f(c) < 0$ indica que la raíz está en $[a, c]$?
2. Si el intervalo inicial mide 8, ¿cuánto mide después de 3 iteraciones?
3. ¿Por qué el método no funciona con $f(x) = x^2$ en $[-1, 1]$?
