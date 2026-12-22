---
title: Linealización de modelos no lineales
description: Ajustar curvas exponenciales o de potencia transformando los datos con logaritmos y usando la misma regresión lineal.
unidad: u08-regresion
orden: 2
borrador: false
idea: Si los datos crecen como una exponencial, sus logaritmos forman una recta; se ajusta esa recta por mínimos cuadrados y luego se deshace el logaritmo.
formula: y = a\,e^{bx} \;\Longrightarrow\; \ln y = \ln a + b\,x
codigo: u08_linealizacion.py
aplicaciones:
  - ley-de-moore
  - linea-de-tendencia
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: nzKjc8-EqpI
    titulo: "Regresión polinomial, exponencial y potencial"
    canal: "Blanca Guillen"
---

## 1. El problema

Una app nueva registró sus usuarios (en miles) durante los primeros meses:

| Mes ($x$) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Usuarios ($y$, miles) | 3 | 5 | 9 | 15 | 27 | 45 |

Cada mes crece **más** que el anterior. Si ajustamos una recta como en la [lección anterior](../minimos-cuadrados/), sale $y = -2.81 + 8.06x$: predice usuarios **negativos** en el mes 0 y se aleja de los datos. ¿Cómo ajustamos una curva que crece cada vez más rápido?

## 2. La idea en una frase

Si los datos crecen como una exponencial, sus logaritmos forman una recta; se ajusta esa recta por mínimos cuadrados y luego se deshace el logaritmo.

## 3. Analogía

Es como leer un mapa con una lupa especial. A simple vista, el camino es una curva difícil de describir. Pero si miras con la "lupa del logaritmo", el camino se ve recto, y una recta ya sabemos ajustarla. Al final te quitas la lupa y traduces la recta de vuelta a la curva.

## 4. Míralo

Mueve el control **Paso**. Primero ves los datos curvándose hacia arriba. En el paso 2 se prueba una recta: los residuos son grandes y $S_r = 155.3$. En el paso 3 aparece el modelo exponencial obtenido con la linealización: pasa casi por todos los puntos y $S_r$ baja a **0.78**. El paso 4 usa el modelo para predecir el mes 6.

## 5. A mano

Queremos $y = a\,e^{bx}$.

**Paso 1. Transformar los datos.** Sacamos el logaritmo natural de cada $y$:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $\ln y$ | 1.0986 | 1.6094 | 2.1972 | 2.7081 | 3.2958 | 3.8067 |

Mira cómo los $\ln y$ suben casi lo mismo cada mes (unos 0.55): ya parecen una recta.

**Paso 2. Ajustar una recta a $(x, \ln y)$** con las fórmulas de la lección anterior ($n = 6$):

1. $\sum x = 15$, $\sum \ln y = 14.7158$, $\sum x \ln y = 46.3448$, $\sum x^2 = 55$.
2. Pendiente: $b = \dfrac{6(46.3448) - 15(14.7158)}{6(55) - 15^2} = \dfrac{57.3318}{105} = 0.5460$.
3. Corte: $\ln a = \dfrac{14.7158}{6} - 0.5460 \cdot \dfrac{15}{6} = 2.4526 - 1.3650 = 1.0876$.

**Paso 3. Deshacer el logaritmo.** $a = e^{1.0876} = 2.967$. El modelo es:

$$
y = 2.967\, e^{0.546x}
$$

**Comprobación:** en el mes 3, $2.967\,e^{0.546 \cdot 3} = 2.967 \cdot 5.145 = 15.3$. El dato real es 15. ✓ Para el mes 6: $2.967\,e^{3.276} = 78.5$ mil usuarios.

## 6. La fórmula

**Modelo exponencial** (crecimiento en porcentaje fijo: poblaciones, contagios, interés compuesto):

$$
y = a\,e^{bx} \;\Longrightarrow\; \ln y = \ln a + b\,x
$$

Se ajusta una recta a los puntos $(x, \ln y)$: la pendiente es $b$ y el corte es $\ln a$.

**Modelo de potencia** (relaciones físicas: área y lado, distancia y tiempo de caída):

$$
y = a\,x^{b} \;\Longrightarrow\; \log y = \log a + b \log x
$$

Se ajusta una recta a los puntos $(\log x, \log y)$: la pendiente es $b$ y el corte es $\log a$.

- $a$: valor de $y$ cuando $x = 0$ (exponencial) o cuando $x = 1$ (potencia).
- $b$: tasa de crecimiento (exponencial) o exponente (potencia).

## 7. El código mínimo

`recta` es la misma regresión de la lección anterior, sin cambios. En `ajuste_exponencial`, la línea *paso 1* transforma los datos con `math.log`, la línea *paso 2* ajusta la recta y la línea *paso 3* deshace el logaritmo con `math.exp`.

## 8. Pruébalo

Ejecuta el código y compara con la sección 5. Después cambia el último dato de `45` a `60`. ¿Cuánto cambia la tasa $b$? Prueba también con un dato `0` en `ys`: ¿qué error aparece y por qué?

## 9. ¿Cuándo falla?

- **Datos cero o negativos.** El logaritmo de 0 o de un número negativo no existe. El modelo exponencial solo sirve si todas las $y$ son positivas.
- **No minimiza el error original.** La linealización hace mínima la suma de cuadrados de los **logaritmos**, no de los datos. En la práctica da a los datos pequeños tanto peso como a los grandes. Si se necesita el ajuste exacto en la escala original, se usa regresión no lineal (por ejemplo, `scipy.optimize.curve_fit`).
- **Elegir el modelo equivocado.** Si los datos dejan de crecer (una app que se satura), la exponencial seguirá subiendo sin límite y las predicciones a futuro serán disparatadas.

## 10. En el software real

- **Ley de Moore:** la famosa observación de que la cantidad de transistores en un chip se duplica cada dos años se obtiene ajustando una exponencial a los datos de muchos procesadores, justo con esta linealización.
- **Línea de tendencia exponencial:** Excel y Google Sheets ofrecen líneas de tendencia "exponencial" y "potencial", que se calculan con logaritmos como en esta lección.
- **Gráficos en escala logarítmica:** cuando una gráfica de contagios o de precios usa eje logarítmico, una exponencial se ve como recta: es la misma "lupa".

## 11. Compáralo

| Modelo | Forma | Transformación | Recta sobre |
|---|---|---|---|
| Lineal | $y = a_0 + a_1 x$ | Ninguna | $(x, y)$ |
| Exponencial | $y = a\,e^{bx}$ | $\ln y$ | $(x, \ln y)$ |
| Potencia | $y = a\,x^b$ | $\log x$ y $\log y$ | $(\log x, \log y)$ |

Pista para elegir: si los $\ln y$ suben de a pasos parecidos, prueba la exponencial; si al duplicar $x$ la $y$ se multiplica siempre por lo mismo, prueba la potencia.

## 12. Practica y resume

**Resumen:** algunos modelos curvos se vuelven rectas al tomar logaritmos. Se ajusta la recta por mínimos cuadrados sobre los datos transformados y luego se deshace la transformación para obtener $a$ y $b$.

**Autoevaluación**
1. ¿Por qué el modelo exponencial no admite datos con $y = 0$?
2. Si $\ln a = 2$ y $b = 0.3$, escribe el modelo exponencial y calcula $y$ en $x = 1$.
3. Para el modelo $y = a\,x^b$, ¿qué puntos debes ajustar con una recta? ¿Qué representa la pendiente?
