---
title: Ecuación de onda (cuerda que vibra)
description: Simular cómo vibra una cuerda de guitarra usando la posición de ahora y la del instante anterior.
unidad: u07-edp
orden: 5
borrador: false
idea: La aceleración de cada punto de la cuerda depende de qué tan curvada está; la posición nueva sale de la de ahora, la del instante anterior y la curvatura.
formula: u_i^{j+1} = 2u_i^j - u_i^{j-1} + r^2 \left( u_{i+1}^j - 2u_i^j + u_{i-1}^j \right)
codigo: u07_onda.py
aplicaciones:
  - sintesis-de-sonido
  - edificios-y-sismos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: GIL8s4uhrYo
    titulo: "Matemáticas Especiales. Clase 2.1: Ecuación de onda de una cuerda en vibración."
    canal: "Facultad de Ciencias UNAL Medellín"
---

## 1. El problema

Pulsas una cuerda de guitarra justo en el centro: la estiras hacia arriba formando un triángulo y la sueltas. Los extremos están fijos. ¿Qué forma tiene la cuerda un instante después? ¿Y medio segundo después?

La altura de la cuerda depende de la posición $x$ y del tiempo $t$. Cumple la **ecuación de onda**:

$$
\frac{\partial^2 u}{\partial t^2} = c^2 \frac{\partial^2 u}{\partial x^2}
$$

A diferencia del calor, aquí aparece la **segunda** derivada en el tiempo: es una aceleración, como en las [EDO de segundo orden](../edo-segundo-orden/).

## 2. La idea en una frase

La aceleración de cada punto de la cuerda depende de qué tan curvada está; la posición nueva sale de la de ahora, la del instante anterior y la curvatura.

## 3. Analogía

Piensa en una fila de personas tomadas de la mano haciendo "la ola". Si tus vecinos están más arriba que tú, te jalan hacia arriba; si están más abajo, hacia abajo. Pero además **traes impulso**: si venías subiendo, sigues subiendo un poco aunque ya estés alto.

Por eso hace falta recordar dónde estabas un instante antes: con eso sabes hacia dónde ibas.

## 4. Míralo

Mueve el control **Paso**. El pico del triángulo se aplana y se reparte en **dos ondas** que viajan hacia los extremos. En el paso 5 la cuerda queda plana; en el paso 10 aparece la forma **invertida** (hacia abajo) y en el paso 20 vuelve exactamente a la línea punteada, que es la forma inicial.

## 5. A mano

Dividimos la cuerda en 11 puntos ($\Delta x = 0.1$). Al inicio, la cuerda tiene forma de triángulo y **está quieta**:

| $x$ | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | … | 1 |
|---|---|---|---|---|---|---|---|---|---|
| Paso 0 | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.4 | … | 0 |

Usamos $r = 1$ (en la sección 6 explicamos qué es).

**Paso 1 (especial).** Como la cuerda parte quieta, no hay "instante anterior". Para el primer paso se usa: $\text{nuevo} = \text{ahora} + \tfrac{r^2}{2} \cdot \text{curvatura}$, donde la curvatura es $\text{derecha} - 2 \cdot \text{él} + \text{izquierda}$.

1. Centro ($x = 0.5$): curvatura $= 0.4 - 2(0.5) + 0.4 = -0.2$. Nuevo: $0.5 + \tfrac{1}{2}(-0.2) = 0.4$.
2. Punto $x = 0.4$: curvatura $= 0.5 - 2(0.4) + 0.3 = 0$. Nuevo: $0.4$ (no cambia).
3. Punto $x = 0.3$: curvatura $= 0.4 - 0.6 + 0.2 = 0$. Sobre la parte recta del triángulo la curvatura es cero, así que nada cambia todavía.

**Paso 2 (regla general).** Ahora sí tenemos "ahora" (paso 1) y "anterior" (paso 0): $\text{nuevo} = 2 \cdot \text{ahora} - \text{anterior} + r^2 \cdot \text{curvatura}$.

1. Centro: curvatura con los valores del paso 1 $= 0.4 - 2(0.4) + 0.4 = 0$. Nuevo: $2(0.4) - 0.5 + 0 = 0.3$.
2. Punto $x = 0.4$: curvatura $= 0.4 - 0.8 + 0.3 = -0.1$. Nuevo: $2(0.4) - 0.4 - 0.1 = 0.3$.
3. Punto $x = 0.3$: curvatura $= 0.4 - 0.6 + 0.2 = 0$. Nuevo: $2(0.3) - 0.3 + 0 = 0.3$.

| Paso | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.4 | 0.3 | 0.2 | 0.1 |
| 1 | 0.1 | 0.2 | 0.3 | 0.4 | 0.4 | 0.4 | 0.3 | 0.2 | 0.1 |
| 2 | 0.1 | 0.2 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.2 | 0.1 |

El pico se va "cortando" en una meseta que se ensancha: son las dos ondas que se separan.

## 6. La fórmula

$$
u_i^{j+1} = 2u_i^j - u_i^{j-1} + r^2 \left( u_{i+1}^j - 2u_i^j + u_{i-1}^j \right)
$$

- $u_i^j$: altura del punto $i$ en el paso $j$ (ahora); $u_i^{j-1}$, en el paso anterior.
- $2u_i^j - u_i^{j-1}$: "sigue como venías". Si el punto subió de 0.3 a 0.4, este término predice 0.5.
- $u_{i+1}^j - 2u_i^j + u_{i-1}^j$: la curvatura. Si es negativa (el punto está en un pico), lo empuja hacia abajo.
- $r = \dfrac{c\,\Delta t}{\Delta x}$: cuántos puntos de la malla recorre la onda en un paso de tiempo. $c$ es la rapidez de la onda en la cuerda.

Sale de reemplazar **las dos** segundas derivadas (en $t$ y en $x$) por diferencias centrales. El primer paso es especial porque la cuerda parte quieta: velocidad inicial cero.

## 7. El código mínimo

El bucle marcado *paso 1* es el primer paso especial de la sección 5. El bucle *paso 2* aplica la regla general con `actual` (ahora) y `anterior`. La línea `anterior, actual = actual, nuevo` avanza en el tiempo: lo que era "ahora" pasa a ser "antes". Al imprimir, el `+ 0` solo evita que Python muestre `-0.0`.

## 8. Pruébalo

Ejecuta el código: en el paso 10 la cuerda está invertida y en el paso 20 vuelve a la forma inicial. Después cambia el `1` de `onda(u0, 1, pasos)` por `1.2`. ¿Qué pasa con los números del paso 20? Prueba también con `0.5`.

## 9. ¿Cuándo falla?

- **Si $r > 1$, el método explota.** Con $r = 1.2$, en el paso 10 la cuerda ya mide más de **800** de altura y en el paso 20, cerca de **134 millones**. La onda avanza más de un punto de la malla por paso y el método "no alcanza a verla". Es la **condición de Courant**: $r \le 1$.
- **Con $r < 1$ es estable, pero la forma se deforma.** Con $r = 0.5$, tras un período completo la cuerda no vuelve exactamente al triángulo: se redondea y queda un error de 0.066 en algunos puntos. A esto se le llama **dispersión numérica**.
- **$r = 1$ es especial.** Para esta ecuación, con $r = 1$ el método es **exacto** en los puntos de la malla: la fórmula se reduce a $u_i^{j+1} = u_{i+1}^j + u_{i-1}^j - u_i^{j-1}$, que copia la onda de un punto al siguiente.

## 10. En el software real

- **Síntesis de sonido:** los instrumentos virtuales por "modelado físico" simulan cuerdas, membranas y tubos con la ecuación de onda para generar sonidos realistas.
- **Sismos:** los programas que simulan cómo viaja un terremoto por el suelo resuelven la ecuación de onda en tres dimensiones con mallas enormes, respetando la condición de Courant.
- **Agua en videojuegos:** las ondas que se forman al tocar la superficie de un estanque se suelen animar con esta misma fórmula sobre una malla de alturas.

## 11. Compáralo

| | Calor (explícito) | Onda (explícito) |
|---|---|---|
| Derivada en el tiempo | Primera: velocidad de cambio | Segunda: aceleración |
| Qué necesita | Solo el paso actual | El actual y el anterior |
| Qué hace con el tiempo | Se suaviza hasta quedarse quieto | Oscila para siempre |
| Condición de estabilidad | $\lambda \le 0.5$ | $r \le 1$ |

El calor "olvida" la forma inicial; la onda la **transporta** sin perderla.

## 12. Practica y resume

**Resumen:** en la ecuación de onda, la aceleración de cada punto depende de la curvatura de la cuerda. El método explícito calcula la posición nueva con la de ahora, la del paso anterior y la curvatura. Es estable solo si $r \le 1$, y con $r = 1$ es exacto.

**Autoevaluación**
1. ¿Por qué el primer paso necesita una fórmula especial?
2. Usando la tabla de la sección 5, calcula el paso 3 del punto central ($x = 0.5$).
3. Si duplicas el número de puntos de la cuerda sin cambiar $\Delta t$, ¿qué le pasa a $r$? ¿Sigue siendo estable?
