---
title: Método de la falsa posición
description: Encontrar la raíz trazando una recta entre los extremos del intervalo, en lugar de partirlo a la mitad.
unidad: u02-raices
orden: 2
borrador: false
idea: Une los dos extremos con una recta y quédate con el punto donde esa recta cruza el cero.
formula: c = b - \frac{f(b)\,(a-b)}{f(a)-f(b)}
codigo: u02_falsa_posicion.py
aplicaciones:
  - busqueda-por-interpolacion
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 2ZQfkJBb6MI
    titulo: "Método de la Falsa posición ejemplo 1"
    canal: "Matemáticas Piña (Profe Piña)"
---

## 1. El problema

Necesitas buscar la palabra *zapato* en un diccionario de papel. ¿Lo abres justo por la mitad? Nadie lo hace: lo abres **casi al final**, porque sabes que la Z está ahí.

La [bisección](../biseccion/) siempre parte el intervalo por la mitad, sin mirar cuánto vale la función en los extremos. Si $f(a) = -5$ y $f(b) = 14$, el cero seguramente está **más cerca de $a$**, porque $-5$ está más cerca de cero que $14$. ¿Podemos aprovechar esa pista?

## 2. La idea en una frase

Une los dos extremos con una recta y quédate con el punto donde esa recta cruza el cero.

## 3. Analogía

Vas por una carretera. En el kilómetro 1 estás 5 metros **bajo** el nivel del mar y en el kilómetro 2 estás 14 metros **sobre** él. ¿Dónde cruzaste el nivel del mar? Si la subida fuera pareja, cruzaste cerca del kilómetro 1, porque te faltaban solo 5 de los 19 metros de subida: en el kilómetro $1 + \frac{5}{19} \approx 1.26$.

Esa cuenta es la falsa posición: **suponer que entre dos puntos la curva es una recta**. Como no lo es del todo, el resultado es una posición "falsa", pero mejor que la mitad.

## 4. Míralo

Mueve el control **Paso**. La línea de color es la recta que une $(a, f(a))$ con $(b, f(b))$, y el punto $c$ es donde esa recta cruza el cero. Observa dos cosas:

- $c$ cae mucho más cerca de la raíz que el punto medio.
- El extremo derecho $b = 2$ **nunca se mueve**: solo avanza $a$. Esto será importante en la sección 9.

## 5. A mano

Buscamos la raíz de $f(x) = x^3 + 4x^2 - 10$ en $[1, 2]$, igual que en la bisección, para poder comparar.

**Paso 0.** Hay cambio de signo: $f(1) = -5$ y $f(2) = 14$.

**Iteración 1**
1. Recta entre $(1, -5)$ y $(2, 14)$. Cruza el cero en $c = 2 - \frac{14 \cdot (1 - 2)}{-5 - 14} = 2 - \frac{14}{19} = 1.263158$
2. Evaluamos: $f(1.263158) = -1.602274$ (negativo)
3. El signo cambia entre $c$ (negativo) y $b = 2$ (positivo) → nuevo intervalo $[1.263158, 2]$
4. Cuánto se movió $c$ desde el inicio $a = 1$: $0.263158$

**Iteración 2**
1. Recta entre $(1.263158, -1.602274)$ y $(2, 14)$: $c = 1.338828$
2. $f(1.338828) = -0.430365$ (negativo)
3. Nuevo intervalo $[1.338828, 2]$
4. Se movió $|1.338828 - 1.263158| = 0.075670$

| Iteración | a | b | c | f(c) | cambio |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 1.263158 | −1.602274 | 0.263158 |
| 2 | 1.263158 | 2 | 1.338828 | −0.430365 | 0.075670 |
| 3 | 1.338828 | 2 | 1.358546 | −0.110009 | 0.019719 |
| 4 | 1.358546 | 2 | 1.363547 | −0.027762 | 0.005001 |
| 5 | 1.363547 | 2 | 1.364807 | −0.006983 | 0.001260 |
| 6 | 1.364807 | 2 | 1.365124 | −0.001755 | 0.000317 |

En la iteración 6, $c$ se movió menos que la tolerancia $0.001$: paramos. La raíz está cerca de $1.3651$. La bisección necesitó **10** iteraciones; aquí bastaron **6**.

## 6. La fórmula

$$
c = b - \frac{f(b)\,(a-b)}{f(a)-f(b)}
$$

- $a$, $b$: extremos del intervalo, con $f(a)$ y $f(b)$ de signos distintos.
- $f(a) - f(b)$: cuánto **sube o baja** la recta entre los dos extremos.
- $a - b$: cuánto **avanza** la recta hacia la izquierda.
- $\frac{f(b)\,(a-b)}{f(a)-f(b)}$: cuánto hay que retroceder desde $b$ para que la recta llegue a cero.
- $c$: el punto donde la recta cruza el eje horizontal, nuestra nueva aproximación.

Es la misma cuenta de la carretera: si en un tramo de largo $(b - a)$ la altura cambia $f(b) - f(a)$, para bajar $f(b)$ metros hay que retroceder la parte proporcional.

## 7. El código mínimo

Es **el mismo esqueleto que la bisección**: solo cambia la línea que calcula $c$. Cada comentario indica el paso de la sección 5.

Como el intervalo no siempre se achica hasta cero (uno de los extremos puede quedarse quieto), aquí se para cuando **$c$ casi no se mueve** entre una iteración y la siguiente.

## 8. Pruébalo

Cambia la tolerancia a `0.000001` y pulsa **Ejecutar**. Después cambia la función por `x**10 - 1` y el intervalo por `0, 1.3`. La raíz verdadera es 1: ¿qué devuelve el programa? La sección 9 explica por qué.

## 9. ¿Cuándo falla?

- **Necesita cambio de signo**, igual que la bisección: si $f(a)$ y $f(b)$ tienen el mismo signo, la recta puede cruzar el cero fuera del intervalo.
- **Un extremo se queda pegado.** Si la curva está muy doblada, uno de los extremos nunca se mueve y $c$ avanza a pasos cada vez más cortos. Con $f(x) = x^{10} - 1$ en $[0, 1.3]$, la bisección termina en 11 iteraciones y la falsa posición en **31**.
- **Puede parar antes de tiempo.** En ese mismo ejemplo, como $c$ avanza tan poco, el programa cree que ya terminó y devuelve $0.9974$, aunque la raíz es $1$: el error es mayor que la tolerancia. *"$c$ casi no se mueve"* no siempre significa *"$c$ está cerca de la raíz"*.

## 10. En el software real

- **Búsqueda por interpolación**: en una lista ordenada con valores repartidos de forma pareja (por ejemplo, números de identificación consecutivos), en lugar de mirar el elemento del medio se estima la posición según los extremos. En promedio encuentra el valor mucho más rápido que la búsqueda binaria; cuando los valores están muy desparejos, puede ser más lenta, igual que la falsa posición con una curva muy doblada.

## 11. Compáralo

Misma función, mismo intervalo $[1, 2]$ y tolerancia $0.001$:

| | [Bisección](../biseccion/) | Falsa posición |
|---|---|---|
| Iteraciones | 10 | 6 |
| ¿Siempre converge? | Sí, si hay cambio de signo | Sí, si hay cambio de signo |
| ¿Sabe cuántas iteraciones necesita? | Sí, se calcula antes de empezar | No |
| Punto débil | Lenta | Un extremo puede quedarse pegado |

El siguiente paso es dejar de exigir el cambio de signo y quedarse siempre con los dos últimos puntos: eso es el [método de la secante](../secante/).

## 12. Practica y resume

**Resumen:** la falsa posición traza una recta entre $(a, f(a))$ y $(b, f(b))$ y se queda con el punto donde esa recta cruza el cero. Conserva el cambio de signo, como la bisección, así que no se pierde; casi siempre es más rápida, pero con curvas muy dobladas un extremo se queda pegado.

**Autoevaluación**
1. Si $f(a) = -1$ y $f(b) = 9$, ¿el punto $c$ queda más cerca de $a$ o de $b$? ¿Por qué?
2. ¿Qué línea del código cambia respecto de la bisección?
3. ¿Por qué no se puede usar el tamaño del intervalo $b - a$ para decidir cuándo parar?
