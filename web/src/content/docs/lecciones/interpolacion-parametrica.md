---
title: Interpolación paramétrica
description: Trazar una curva por puntos dados en orden, aunque dé vueltas o se cruce, interpolando por separado cada coordenada en función de un parámetro t.
unidad: u04-interpolacion
orden: 6
borrador: false
idea: Numera los puntos con un parámetro t e interpola x(t) e y(t) por separado; así la curva puede dar vueltas y cruzarse.
formula: \big(x(t),\, y(t)\big), \qquad x(t_i) = x_i,\;\; y(t_i) = y_i
codigo: u04_parametrica.py
aplicaciones:
  - caminos-en-videojuegos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
---

## 1. El problema

Ahora miramos el dron **desde arriba**. Debe pasar, en este orden, por cuatro puntos del terreno: $(0, 0)$, luego $(2, 2)$, luego $(0, 2)$ y por último $(2, 0)$. El camino **vuelve hacia atrás** y **se cruza a sí mismo**.

Todo lo que vimos en la unidad busca una función $y(x)$: una sola altura por cada $x$. Este camino no lo es: en $x = 1$ el dron pasa **tres veces**, a distintas $y$. Ningún polinomio ni trazador $y(x)$ puede dibujarlo.

## 2. La idea en una frase

Numera los puntos con un parámetro t e interpola x(t) e y(t) por separado; así la curva puede dar vueltas y cruzarse.

## 3. Analogía

Piensa en el **GPS de una carrera**: en vez de preguntar "¿a qué altura del mapa está el corredor en tal longitud?", el GPS anota "en el minuto 1 estaba aquí, en el minuto 2 allá". Con el tiempo como guía, el recorrido puede dar todas las vueltas que quiera. El parámetro $t$ hace de **reloj**: cada coordenada se interpola según el reloj, no según la otra coordenada.

## 4. Míralo

Mueve el control **Paso**. El "lápiz" avanza de punto en punto siguiendo el reloj $t$: de $t = 0$ a $1$ sube en diagonal; de $1$ a $2$ **vuelve hacia la izquierda**; de $2$ a $3$ baja y **cruza** su propio camino. Las dos coordenadas se calcularon por separado, con [Lagrange](../lagrange/).

## 5. A mano

**Paso 1**, numerar los puntos: $t = 0, 1, 2, 3$. Así obtenemos **dos** tablas de interpolación comunes:

| $t$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| $x$ | 0 | 2 | 0 | 2 |
| $y$ | 0 | 2 | 2 | 0 |

Cada fila sí es una función de $t$: un valor por cada $t$.

**Pasos 2 y 3**, interpolar cada fila. Las $t$ son $0, 1, 2, 3$, las mismas que las $x$ del dron en la lección de [Lagrange](../lagrange/), así que las piezas en $t = 1.5$ ya las conocemos: $-0.0625$, $0.5625$, $0.5625$ y $-0.0625$.

$$
\begin{aligned}
x(1.5) &= 0(-0.0625) + 2(0.5625) + 0(0.5625) + 2(-0.0625) = 1\\
y(1.5) &= 0(-0.0625) + 2(0.5625) + 2(0.5625) + 0(-0.0625) = 2.25
\end{aligned}
$$

A mitad de camino entre el punto 1 y el 2, el dron está en $(1, 2.25)$: arriba del segmento que une $(2, 2)$ con $(0, 2)$, porque la curva hace un arco.

## 6. La fórmula

$$
\big(x(t),\, y(t)\big)
\qquad\text{con}\qquad
x(t_i) = x_i,\quad y(t_i) = y_i
$$

- $t$: el **parámetro**, un número que crece a lo largo del camino. Lo más simple es $t_i = 0, 1, 2, \dots$ (el número de cada punto).
- $x(t)$ e $y(t)$: dos interpolaciones **independientes**, con cualquier método de la unidad: [Lagrange](../lagrange/), [Newton](../diferencias-divididas/) o un [trazador cúbico](../trazador-cubico/).
- En 3D se agrega $z(t)$, igual de fácil.

**Elegir mejor $t$.** Si los puntos están a distancias muy distintas, conviene que $t$ crezca según la distancia recorrida entre puntos (parametrización por "longitud de cuerda"). Así el lápiz no corre en los tramos largos ni se frena en los cortos.

## 7. El código mínimo

Reutiliza las dos funciones de [Lagrange](../lagrange/). `curva` numera los puntos (paso 1) e interpola por separado las $x$ (paso 2) y las $y$ (paso 3). No hace falta nada nuevo: la idea está en **cómo** se usan los métodos que ya conocías.

## 8. Pruébalo

Pulsa **Ejecutar** y compara el resultado en $t = 1.5$ con la sección 5. Luego cierra el camino: agrega `(0, 0)` al final de `puntos` para que el dron vuelva al inicio. Prueba también una letra o una figura propia, por ejemplo los puntos de un cuadrado `[(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]`: ¿la curva sale cuadrada o redondeada? ¿Por qué?

## 9. ¿Cuándo falla?

- **Con muchos puntos, Lagrange oscila** (fenómeno de Runge) también aquí. Para dibujos con decenas de puntos se usa un [trazador cúbico](../trazador-cubico/) para $x(t)$ y otro para $y(t)$.
- **La elección de $t$ cambia la forma.** Con $t = 0, 1, 2, \dots$ y puntos muy desparejos, la curva puede formar bucles que no esperabas. La parametrización por distancia lo suaviza.
- **Las esquinas se redondean**: una curva suave no puede tener esquinas, así que un cuadrado sale redondeado. Si quieres esquinas, divide el dibujo en varias curvas.
- **Es una curva, no una función**: no tiene sentido preguntar "¿cuánto vale $y$ en $x = 1$?", porque puede haber varias respuestas.

## 10. En el software real

- **Videojuegos y cine**: las cámaras que recorren una escena pasando por puntos elegidos siguen curvas paramétricas (por ejemplo, de Catmull-Rom), con $x(t)$, $y(t)$ y $z(t)$ por separado.
- **Diseño y fuentes**: las letras de este texto están hechas de curvas paramétricas (las curvas de Bézier, parientes cercanas de las de aquí). Las herramientas de pluma de los programas de dibujo las crean.
- **SciPy**: `scipy.interpolate.make_splprep` (y la clásica `splprep`) arma un trazador paramétrico por una lista de puntos.

## 11. Compáralo

| | Interpolación de $y(x)$ (lecciones anteriores) | Interpolación paramétrica |
|---|---|---|
| Qué se interpola | $y$ en función de $x$ | $x$ e $y$ en función de $t$ |
| ¿Puede volver atrás o cruzarse? | No | Sí |
| ¿Importa el orden de los puntos? | No (se ordenan por $x$) | Sí: es el orden del recorrido |
| Pregunta que responde | ¿Cuánto vale $y$ en tal $x$? | ¿Dónde está el punto en tal momento $t$? |
| Métodos | Cualquiera de la unidad | Los mismos, aplicados dos veces |

## 12. Practica y resume

**Resumen:** la interpolación paramétrica dibuja curvas que no son funciones, como caminos que vuelven o se cruzan. Se numeran los puntos con un parámetro $t$ y se interpolan $x(t)$ e $y(t)$ por separado, con los métodos de siempre. Es la base de los caminos de cámara, las letras y los dibujos vectoriales.

**Autoevaluación**
1. Con los puntos $(1, 0)$, $(0, 1)$ y $(-1, 0)$ y $t = 0, 1, 2$, calcula $x(0.5)$ e $y(0.5)$ con Lagrange.
2. ¿Por qué el camino del dron de esta lección no puede escribirse como $y(x)$?
3. Si los puntos estuvieran a distancias muy distintas, ¿cómo elegirías los valores de $t$?
