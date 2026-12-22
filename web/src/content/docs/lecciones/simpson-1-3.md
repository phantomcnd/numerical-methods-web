---
title: Regla de Simpson 1/3
description: Integrar cambiando la curva por parábolas, una cada dos tramos, para obtener mucha más precisión con los mismos puntos que el trapecio.
unidad: u05-integracion
orden: 2
borrador: false
idea: En vez de rectas, pasa una parábola cada tres puntos; con los mismos datos, el error baja muchísimo.
formula: \int_a^b f(x)\,dx \approx \frac{h}{3}\left[f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + 4f_{n-1} + f_n\right]
codigo: u05_simpson_13.py
aplicaciones:
  - integrar-datos-scipy
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: t1v9z0DB8mA
    titulo: "INTEGRACIÓN NUMÉRICA - Regla de simpson 1/3 - Ejemplo 01"
    canal: "Profesor Manuel García"
---

## 1. El problema

Con 7 mediciones del panel solar (cada 2 horas), el [trapecio](../trapecio/) dio $7.4641$ kWh, con un error de $0.175$. Para mejorar habría que medir más seguido. Pero ¿y si los datos ya están tomados y no hay más?

El trapecio desperdicia información: une los puntos con **rectas**, aunque la curva claramente se dobla. ¿Podemos sacar más provecho de los **mismos** 7 puntos?

## 2. La idea en una frase

En vez de rectas, pasa una parábola cada tres puntos; con los mismos datos, el error baja muchísimo.

## 3. Analogía

Volvamos al topógrafo que unía estacas con cuerdas rectas. Ahora usa una **regla flexible** que, apoyada en tres estacas seguidas, se dobla en forma de arco. Ese arco sigue el borde curvo del terreno mucho mejor que dos cuerdas rectas. Con las mismas estacas, la medición es mucho más fiel.

## 4. Míralo

Mueve el control **Paso**. Cada parábola (línea gruesa) cubre **dos** tramos y pasa por tres puntos. Con 2 tramos hay una sola parábola, que da $8.0$ (error $0.36$): con solo 3 puntos, ya es mucho mejor que el trapecio con 3 puntos ($6.0$, error $1.64$). Con 6 tramos, las tres parábolas casi no se distinguen de la curva real: error $0.0033$.

## 5. A mano

Los mismos 7 puntos del panel, $h = 2$:

| $t$ (h) | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| $P(t)$ | 0 | 0.5 | 0.8660 | 1 | 0.8660 | 0.5 | 0 |
| peso | 1 | 4 | 2 | 4 | 2 | 4 | 1 |

**Paso 1**, el ancho $h = 2$ y el número de tramos, $6$, que debe ser **par** (cada parábola usa dos tramos).

**Paso 2**, los pesos: $1$ en los extremos, $4$ en los puntos impares (el centro de cada parábola) y $2$ en los pares interiores (donde terminan una parábola y empieza la siguiente).

$$
\begin{aligned}
\text{suma} &= 0 + 4(0.5 + 1 + 0.5) + 2(0.8660 + 0.8660) + 0\\
&= 8 + 3.4641 = 11.4641
\end{aligned}
$$

**Paso 3**, multiplicar por $\frac{h}{3} = \frac{2}{3}$:

$$
\text{Energía} \approx \frac{2}{3} \times 11.4641 = 7.6427 \text{ kWh}
$$

Error: $7.6427 - 7.6394 = 0.0033$. Con los **mismos** puntos que el trapecio, el error es **53 veces menor**.

**¿De dónde salen los pesos 1, 4, 1?** El área bajo la parábola que pasa por tres puntos separados por $h$ es exactamente $\frac{h}{3}(f_0 + 4f_1 + f_2)$: el punto del medio pesa cuatro veces más. Al pegar varias parábolas, los puntos de unión suman $1 + 1 = 2$.

## 6. La fórmula

$$
\begin{aligned}
\int_a^b f(x)\,dx \approx \frac{h}{3}\Big[&f_0 + 4f_1 + 2f_2 + 4f_3 + \dots \\
&+ 2f_{n-2} + 4f_{n-1} + f_n\Big]
\end{aligned}
$$

- $n$ debe ser **par**; $h = \frac{b - a}{n}$.
- El nombre "1/3" viene del factor $\frac{h}{3}$.
- **Error**: aproximadamente $-\frac{(b - a)\,h^4}{180} f^{(4)}$, con $f^{(4)}$ la cuarta derivada. Si $h$ se divide por 2, el error se divide por **16** (el trapecio solo por 4).
- **Sorpresa**: aunque usa parábolas, Simpson es exacto también para **cúbicas** ($f^{(4)} = 0$). Los errores de las dos mitades de cada parábola se cancelan.

## 7. El código mínimo

`simpson_13` revisa que el número de tramos sea par, calcula $h$ (paso 1), suma cada punto con su peso, $4$ para los impares y $2$ para los pares (paso 2), y multiplica por $\frac{h}{3}$ (paso 3).

## 8. Pruébalo

Pulsa **Ejecutar**. Luego prueba con `12` tramos: el error debería dividirse por unos 16. Pide `simpson_13(P, 0, 12, 5)`: ¿qué pasa y por qué? Por último, integra una cúbica con solo 2 tramos, `simpson_13(lambda x: x**3, 0, 2, 2)`. El valor exacto es $4$: ¿lo da?

## 9. ¿Cuándo falla?

- **Necesita un número par de tramos.** Con datos medidos en una cantidad impar de tramos, se combina con [Simpson 3/8](../simpson-3-8/) en los últimos tres tramos.
- **Necesita tramos iguales.** Con anchos distintos hay versiones más complejas, o se usa el [trapecio](../trapecio/).
- **Funciones con saltos o picos**: la ventaja de Simpson depende de que la curva sea suave. Si la función tiene una esquina o un salto, Simpson no es mucho mejor que el trapecio.
- **Datos con ruido**: si las mediciones tienen errores grandes, el peso 4 los amplifica un poco; la precisión extra no sirve si los datos no la tienen.

## 10. En el software real

- **SciPy**: `scipy.integrate.simpson(ys, x=xs)` aplica Simpson a una tabla de datos; si el número de tramos es impar, corrige el último tramo con una fórmula especial.
- **Laboratorios y farmacología**: el "área bajo la curva" de la concentración de un medicamento en la sangre se calcula con estas reglas a partir de las muestras.

## 11. Compáralo

| | [Trapecio](../trapecio/) | Simpson 1/3 | [Simpson 3/8](../simpson-3-8/) |
|---|---|---|---|
| Pieza | Recta (2 puntos) | Parábola (3 puntos) | Cúbica (4 puntos) |
| Pesos | 1, 2, 2, …, 2, 1 | 1, 4, 2, 4, …, 4, 1 | 1, 3, 3, 2, …, 3, 3, 1 |
| Tramos | Cualquier número | Par | Múltiplo de 3 |
| Exacto hasta grado | 1 | 3 | 3 |
| Error si $h \to h/2$ | ÷ 4 | ÷ 16 | ÷ 16 |
| Panel, 6 tramos | 7.4641 | **7.6427** | 7.6471 |

## 12. Practica y resume

**Resumen:** Simpson 1/3 pasa una parábola cada dos tramos y suma $\frac{h}{3}[f_0 + 4f_1 + 2f_2 + \dots + 4f_{n-1} + f_n]$. Con los mismos puntos que el trapecio es muchísimo más preciso: su error es proporcional a $h^4$ y es exacto hasta para cúbicas. Solo pide un número par de tramos iguales.

**Autoevaluación**
1. Calcula $\int_0^2 x^2\,dx$ con Simpson y 2 tramos. ¿Da exacto? ¿Por qué?
2. ¿Por qué los puntos pares interiores llevan peso 2 y no 1?
3. Si con 10 tramos el error es $0.0016$, ¿cuál esperas con 20 tramos?
