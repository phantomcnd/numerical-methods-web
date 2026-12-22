---
title: Diferenciación numérica
description: Estimar la derivada (la pendiente o rapidez de cambio) de una función o de datos medidos con diferencias entre valores cercanos.
unidad: u05-integracion
orden: 6
borrador: false
idea: La pendiente en un punto se aproxima con la de una recta que pasa por puntos cercanos; mejor si son uno a cada lado.
formula: f'(x) \approx \frac{f(x + h) - f(x - h)}{2h}
codigo: u05_diferenciacion.py
aplicaciones:
  - verificar-gradientes
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: dKTFuD7j9xM
    titulo: "Diferencias Finitas (Diferenciación Numérica)"
    canal: "Alex X. Jerves"
---

## 1. El problema

Cuatro horas después del amanecer, ¿qué tan rápido está **subiendo** la potencia del panel solar? Esa rapidez de cambio es la **derivada**, $P'(4)$, en kW por hora. Sirve, por ejemplo, para que la red eléctrica sepa cuánto tiene que compensar.

Con la fórmula $P(t) = \sin\left(\frac{\pi t}{12}\right)$ podríamos derivar a mano: $P'(4) = \frac{\pi}{12}\cos\frac{\pi}{3} \approx 0.1309$. Pero el panel real solo da **mediciones**. ¿Cómo se calcula una pendiente con una tabla de números?

## 2. La idea en una frase

La pendiente en un punto se aproxima con la de una recta que pasa por puntos cercanos; mejor si son uno a cada lado.

## 3. Analogía

El velocímetro de una bicicleta no puede medir la velocidad "en un instante": cuenta cuántas veces gira la rueda en un intervalo corto y divide la distancia por el tiempo. Eso es una **diferencia**. Si el intervalo es muy largo, mezcla momentos distintos; si es muy corto, cualquier pequeño error en la medición se exagera. Hay un intervalo justo.

## 4. Míralo

Mueve el control **Paso**. La recta punteada es la tangente real en $t = 4$; la gruesa, la recta que usa cada fórmula.

- **Adelante** (con $t = 4$ y $t = 6$) queda **por debajo**: la curva se va aplanando.
- **Atrás** (con $t = 2$ y $t = 4$) queda **por encima**.
- **Central** (con $t = 2$ y $t = 6$) es casi paralela a la tangente: los errores de los dos lados se compensan.

Con $h$ más pequeño, la recta central se pega a la tangente.

## 5. A mano

Con las mediciones cada 2 horas ($h = 2$): $P(2) = 0.5$, $P(4) = 0.8660$, $P(6) = 1$.

**Paso 1, hacia adelante**:

$$
P'(4) \approx \frac{P(6) - P(4)}{2} = \frac{1 - 0.8660}{2} = 0.0670
$$

**Paso 2, hacia atrás**:

$$
P'(4) \approx \frac{P(4) - P(2)}{2} = \frac{0.8660 - 0.5}{2} = 0.1830
$$

**Paso 3, central** (un punto a cada lado):

$$
P'(4) \approx \frac{P(6) - P(2)}{2 \cdot 2} = \frac{1 - 0.5}{4} = 0.125
$$

Comparadas con el valor real, $0.1309$: adelante se equivoca en $0.064$, atrás en $0.052$ y la central solo en $0.006$, **diez veces menos**, con los mismos datos.

**¿Y si achicamos $h$?** Con la fórmula (no con los datos) podemos probar:

| $h$ | Error hacia adelante | Error central |
|---|---|---|
| 1 | 0.031 | 0.0015 |
| 0.1 | 0.0030 | 0.000015 |
| 0.0001 | 0.000003 | 0.00000000001 |
| 0.000000000001 | 0.0001 | 0.00005 |

Al principio, el error de adelante baja como $h$ y el de la central como $h^2$. Pero con $h$ **demasiado** pequeño el error **vuelve a crecer**: $P(4 + h)$ y $P(4 - h)$ son casi iguales y al restarlos se pierden las cifras, el redondeo que vimos en la Unidad 1.

## 6. La fórmula

$$
\underbrace{f'(x) \approx \frac{f(x + h) - f(x)}{h}}_{\text{adelante, error} \,\propto\, h}
\qquad
\underbrace{f'(x) \approx \frac{f(x) - f(x - h)}{h}}_{\text{atrás, error} \,\propto\, h}
$$

$$
\underbrace{f'(x) \approx \frac{f(x + h) - f(x - h)}{2h}}_{\text{central, error} \,\propto\, h^2}
$$

- $f'(x)$: la derivada, la pendiente de la curva en $x$.
- $h$: la distancia a los puntos vecinos.
- **Con datos**: en los puntos interiores se usa la central. En los extremos (donde no hay vecino de un lado) se usan fórmulas de tres puntos hacia un solo lado, como $\frac{-3f_0 + 4f_1 - f_2}{2h}$, que también tienen error $\propto h^2$.
- **Segunda derivada** (la curvatura): $f''(x) \approx \frac{f(x + h) - 2f(x) + f(x - h)}{h^2}$. La usaremos en las Unidades 6 y 7.

## 7. El código mínimo

Tres funciones de una línea: hacia adelante (paso 1), hacia atrás (paso 2) y central (paso 3). El bucle las compara con $h = 2$, $1$ y $0.1$, mostrando 8 decimales (`:.8f`).

## 8. Pruébalo

Pulsa **Ejecutar** y mira cómo la central llega a $0.13088$ con $h = 0.1$. Agrega `1e-6`, `1e-10` y `1e-13` a la lista de valores de `h` (y cambia `.8f` por `.15f` para ver más cifras): ¿en qué momento la central **empeora**? Ahora "ensucia" la función, por ejemplo `return math.sin(math.pi * t / 12) + 0.001 * math.sin(1000 * t)` (un ruido pequeño). ¿Qué pasa con la derivada para $h$ pequeños?

## 9. ¿Cuándo falla?

- **$h$ demasiado pequeño**: la resta de dos números casi iguales pierde cifras (cancelación). Para la central en doble precisión, el mejor $h$ suele estar cerca de $10^{-5}$; más chico, empeora.
- **Datos con ruido**: derivar **amplifica** el ruido, porque divide una diferencia pequeña por un $h$ pequeño. Con datos de sensores, primero se suaviza (por ejemplo, con una regresión, que veremos en la Unidad 8, o con un promedio móvil) y después se deriva.
- **Funciones con esquinas o saltos**: allí la derivada no existe; la fórmula dará un número, pero no significa nada.
- Derivar es **más delicado que integrar**: integrar promedia y suaviza los errores; derivar los exagera.

## 10. En el software real

- **Inteligencia artificial**: para comprobar que las derivadas de una red neuronal están bien programadas, se comparan con diferencias centrales ("verificación de gradientes").
- **NumPy**: `numpy.gradient(ys, xs)` deriva una tabla de datos con diferencias centrales en el interior y de un solo lado en los extremos.
- **Imágenes**: los filtros que detectan bordes (como el de Sobel) calculan diferencias entre píxeles vecinos: un borde es donde el brillo cambia rápido.

## 11. Compáralo

$P'(4)$, valor real $0.1309$:

| Fórmula | Puntos usados | $h = 2$ | $h = 0.1$ | Error $\propto$ |
|---|---|---|---|---|
| Hacia adelante | $x,\ x + h$ | 0.0670 | 0.1279 | $h$ |
| Hacia atrás | $x - h,\ x$ | 0.1830 | 0.1339 | $h$ |
| Central | $x - h,\ x + h$ | 0.1250 | 0.13088 | $h^2$ |

| | [Integración](../trapecio/) | Diferenciación |
|---|---|---|
| Con el ruido de los datos | Lo suaviza (promedia) | Lo amplifica |
| Con $h$ muy pequeño | Mejora (hasta el redondeo) | Empeora por cancelación |

## 12. Practica y resume

**Resumen:** la derivada se aproxima con la pendiente de una recta entre puntos cercanos. La diferencia central, $\frac{f(x + h) - f(x - h)}{2h}$, tiene error proporcional a $h^2$ y es mucho mejor que las de un solo lado (error $\propto h$). Pero $h$ no debe ser demasiado pequeño, porque el redondeo y el ruido de los datos crecen al dividir por $h$.

**Autoevaluación**
1. Con $f(1) = 2$, $f(1.5) = 3.1$ y $f(2) = 4.4$, estima $f'(1.5)$ con la diferencia central.
2. Si con $h = 0.1$ el error de la central es $0.0004$, ¿qué esperas con $h = 0.05$?
3. ¿Por qué derivar datos de un sensor con ruido es más peligroso que integrarlos?
