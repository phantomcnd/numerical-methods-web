---
title: Integral intuitiva
description: La integral como el área bajo una curva, calculada sumando rectángulos cada vez más finos.
unidad: u00-nivelacion
orden: 5
borrador: false
idea: La integral es el área bajo una curva; se aproxima partiendo el área en rectángulos delgados y sumándolos, y cuanto más finos son, mejor es la aproximación.
formula: \int_a^b f(x)\,dx \approx \sum_{i=0}^{n-1} f(x_i)\,\Delta x
codigo: u00_integral.py
aplicaciones:
  - medidores-de-energia
  - fisica-por-fotograma
referencias:
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: xAdSyK7xgAg
    titulo: "01.Introducción al Cálculo Integral. ¿Qué es una Integral Definida? ¿Qué es una Integral Indefinida?"
    canal: "CienciAlegarte"
---

## 1. El problema

Un auto va a 60 km/h durante 2 horas. ¿Cuánto recorrió? Fácil: $60 \times 2 = 120$ km. Si dibujas la velocidad contra el tiempo, es una línea horizontal, y los 120 km son el **área del rectángulo** bajo ella.

Pero si la velocidad cambia todo el tiempo (acelera, frena, para en semáforos), ya no hay un rectángulo. ¿Cómo calculas la distancia? Necesitas el **área bajo una curva**: eso es una **integral**.

## 2. La idea en una frase

La integral es el área bajo una curva; se aproxima partiendo el área en rectángulos delgados y sumándolos, y cuanto más finos son, mejor es la aproximación.

## 3. Analogía

Quieres saber cuánta pintura necesitas para un mural con el borde superior curvo. Lo divides en franjas verticales angostas; cada franja es casi un rectángulo (ancho × alto), y sumas las áreas. Con franjas más angostas, el error en el borde curvo se hace más pequeño.

## 4. Míralo

Mueve el control **Paso**. Queremos el área bajo $f(x) = x^2$ entre 0 y 2 (la curva punteada). Con 2 rectángulos el área es 1; con 4, 1.75; con 8, 2.19; con 16, 2.42; con 32, 2.54. Los rectángulos se ajustan cada vez mejor a la curva y el área se acerca al valor exacto, $8/3 \approx 2.667$.

## 5. A mano

Área bajo $f(x) = x^2$ entre $x = 0$ y $x = 2$, con 4 rectángulos.

**Paso 1. Ancho de cada rectángulo:** $\Delta x = \dfrac{2 - 0}{4} = 0.5$.

**Paso 2. Altura:** usamos el valor de $f$ en el borde izquierdo de cada rectángulo.

| Rectángulo | Borde izquierdo $x_i$ | Altura $f(x_i) = x_i^2$ | Área $= f(x_i) \cdot 0.5$ |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0.5 | 0.25 | 0.125 |
| 3 | 1 | 1 | 0.5 |
| 4 | 1.5 | 2.25 | 1.125 |

**Paso 3. Sumar:** $0 + 0.125 + 0.5 + 1.125 = 1.75$.

**Paso 4. Mejorar:** con más rectángulos el resultado se acerca a $8/3 = 2.6667$:

| Rectángulos | Área |
|---|---|
| 2 | 1.0000 |
| 4 | 1.7500 |
| 8 | 2.1875 |
| 100 | 2.6268 |
| 1000 | 2.6627 |

Siempre queda un poco por debajo, porque $x^2$ sube y el borde izquierdo es la parte más baja de cada franja.

## 6. La fórmula

$$
\int_a^b f(x)\,dx \approx \sum_{i=0}^{n-1} f(x_i)\,\Delta x
$$

- $\int_a^b f(x)\,dx$: la integral de $f$ entre $a$ y $b$ (el área bajo la curva). La $\int$ es una "S" alargada, de **suma**.
- $\Delta x = \dfrac{b - a}{n}$: el ancho de cada rectángulo.
- $x_i = a + i\,\Delta x$: el borde izquierdo del rectángulo número $i$.
- $f(x_i)\,\Delta x$: el área de un rectángulo (alto × ancho).
- $\sum$: "suma todos" (ver la lección de [notación](../notacion-matematica/)).

**Área negativa:** si la curva está por debajo del eje, $f(x) < 0$ y esa parte resta. Por ejemplo, si $f$ es la velocidad, ir en reversa resta distancia.

## 7. El código mínimo

`area_rectangulos` sigue la sección 5: *paso 1* calcula el ancho, *paso 2* ubica el borde izquierdo de cada rectángulo y *paso 3* suma alto × ancho. El `for` final prueba con más y más rectángulos.

## 8. Pruébalo

Ejecuta el código y compara con la tabla de la sección 5. Después cambia `x = a + i * ancho` por `x = a + (i + 0.5) * ancho` (la altura en el **medio** de cada rectángulo). ¿Con 4 rectángulos el área queda más cerca de 2.6667? En la [Unidad 5](../trapecio/) verás métodos todavía mejores.

## 9. ¿Cuándo falla?

- **Pocos rectángulos en curvas que cambian rápido:** si la función sube y baja mucho, rectángulos anchos se "saltan" los detalles.
- **Funciones que se disparan:** $1/x$ entre 0 y 1 tiene un área infinita; ningún número de rectángulos da un resultado fijo.
- **Olvidar el ancho:** sumar solo las alturas $f(x_i)$ sin multiplicar por $\Delta x$ da un número que crece con $n$ y no se acerca a nada.

## 10. En el software real

- **Medidores de energía y relojes deportivos:** el medidor de luz mide la potencia cada instante y suma potencia × tiempo para dar los kWh; el reloj suma velocidad × tiempo para dar los kilómetros recorridos.
- **Videojuegos:** en cada fotograma, la posición se actualiza con velocidad × tiempo del fotograma: es sumar un rectángulo más del área bajo la velocidad.
- **Estadística:** la probabilidad de que un valor caiga en un rango es el área bajo una curva (la "campana").

## 11. Compáralo

| | Derivada | Integral |
|---|---|---|
| Pregunta | ¿Qué tan rápido cambia? | ¿Cuánto se acumula? |
| Geometría | Pendiente de la curva | Área bajo la curva |
| De la posición… | …sale la velocidad | De la velocidad sale la posición |
| Aproximación | $\dfrac{f(x+h) - f(x)}{h}$ | $\sum f(x_i)\,\Delta x$ |

Son operaciones inversas: derivar deshace integrar, y viceversa.

## 12. Practica y resume

**Resumen:** la integral de $f$ entre $a$ y $b$ es el área bajo la curva. Se aproxima con rectángulos de ancho $\Delta x$ y alto $f(x_i)$; al usar más rectángulos, la suma se acerca al área exacta.

**Autoevaluación**
1. Calcula el área bajo $f(x) = x^2$ entre 0 y 2 con 2 rectángulos usando el borde **derecho**. ¿Queda por encima o por debajo de $8/3$?
2. Un ciclista va a 10 m/s durante 5 s y luego a 6 m/s durante 5 s. Dibuja la velocidad y calcula la distancia como un área.
3. ¿Por qué con rectángulos de borde izquierdo el área de $x^2$ siempre queda por debajo del valor exacto?
