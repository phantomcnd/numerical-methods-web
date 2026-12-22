---
title: Cuadratura de Gauss
description: Integrar con muy pocas evaluaciones de la función, eligiendo con astucia dónde evaluarla y cuánto pesa cada valor.
unidad: u05-integracion
orden: 4
borrador: false
idea: Si puedes elegir dónde medir, unos pocos puntos bien ubicados y bien pesados integran con más precisión que muchos puntos equiespaciados.
formula: \int_{-1}^{1} f(u)\,du \approx \sum_{i=1}^{k} w_i\, f(u_i)
codigo: u05_cuadratura_gauss.py
aplicaciones:
  - elementos-finitos
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: 28_E5nYvEJk
    titulo: "Cuadratura de Gauss"
    canal: "Victoria Chávez"
---

## 1. El problema

Las reglas anteriores usan puntos **igualmente espaciados**, porque así suelen venir los datos. Pero a veces tenemos la **función** y cada evaluación es cara. Por ejemplo, un simulador de estructuras calcula millones de integrales, y cada valor de la función puede requerir resolver un pequeño sistema de ecuaciones.

Si podemos **elegir** dónde evaluar, ¿hay lugares mejores que otros? Con solo 3 evaluaciones, [Simpson 1/3](../simpson-1-3/) le erra al panel solar por $0.36$ kWh. ¿Se puede hacer mucho mejor con las **mismas 3**?

## 2. La idea en una frase

Si puedes elegir dónde medir, unos pocos puntos bien ubicados y bien pesados integran con más precisión que muchos puntos equiespaciados.

## 3. Analogía

Para saber la temperatura promedio de una habitación con solo dos termómetros, no los pondrías pegados a las paredes (donde la temperatura es atípica): los pondrías **un poco hacia adentro**, en lugares representativos. Gauss calculó exactamente dónde poner los "termómetros" y cuánto debe pesar cada uno para que el promedio sea lo más fiel posible.

## 4. Míralo

Mueve el control **Paso**. Los puntos marcan dónde evalúa Gauss y la curva gruesa es el polinomio que pasa por ellos: su área es la estimación. Con 1 punto (el centro) la estimación es un rectángulo: $12$ kWh. Con 2 puntos, error $0.25$. Con 3, error $0.005$. Con **4 puntos**, el error es $0.00006$: mejor que Simpson 1/3 con 13 puntos.

Fíjate en que los puntos **no** están en los extremos ni igualmente espaciados.

## 5. A mano

Las tablas de Gauss vienen para el intervalo $[-1, 1]$. **Cambio de variable**: el intervalo $[0, 12]$ tiene centro $6$ y mitad de ancho $6$, así que cada $u$ de la tabla corresponde a $t = 6 + 6u$, y el resultado se multiplica por $6$.

**Con 2 puntos**: $u = \pm\frac{1}{\sqrt{3}} \approx \pm 0.5774$, pesos $1$ y $1$ (paso 1).

$$
\begin{aligned}
t &= 6 \mp 6(0.5774) = 2.5359 \;\text{ y }\; 9.4641\\
P(2.5359) &= P(9.4641) = 0.6162
\end{aligned}
$$

Paso 2:

$$
\text{Energía} \approx 6\,(0.6162 + 0.6162) = 7.3943 \text{ kWh} \quad (\text{error } 0.245)
$$

**Con 3 puntos**: $u = 0$ y $u = \pm\sqrt{3/5} \approx \pm 0.7746$, con pesos $\frac{8}{9}$ y $\frac{5}{9}$.

$$
t = 1.3524,\; 6,\; 10.6476
\qquad
P = 0.3467,\; 1,\; 0.3467
$$

$$
\begin{aligned}
\text{Energía} &\approx 6\left[\tfrac{5}{9}(0.3467) + \tfrac{8}{9}(1) + \tfrac{5}{9}(0.3467)\right]\\
&= 6 \times 1.2741 = 7.6447 \text{ kWh} \quad (\text{error } 0.0053)
\end{aligned}
$$

Con 3 evaluaciones, **68 veces** mejor que Simpson con 3 puntos.

**¿De dónde salen esos números?** Con 2 puntos hay 4 cosas por elegir (dos lugares y dos pesos). Se eligen para que la regla sea **exacta** para $1$, $u$, $u^2$ y $u^3$. Por ejemplo, para $u^2$: $w_1 u_1^2 + w_2 u_2^2 = \int_{-1}^{1} u^2\,du = \frac{2}{3}$. Con $w_1 = w_2 = 1$ y $u_2 = -u_1$, sale $2u_1^2 = \frac{2}{3}$, es decir $u_1 = \frac{1}{\sqrt{3}}$.

## 6. La fórmula

$$
\int_{-1}^{1} f(u)\,du \approx \sum_{i=1}^{k} w_i\, f(u_i)
$$

$$
\int_a^b f(t)\,dt = \frac{b - a}{2}\int_{-1}^{1} f\!\left(\frac{a + b}{2} + \frac{b - a}{2}\,u\right) du
$$

| Puntos $k$ | Lugares $u_i$ | Pesos $w_i$ |
|---|---|---|
| 1 | $0$ | $2$ |
| 2 | $\pm\frac{1}{\sqrt{3}} \approx \pm 0.5774$ | $1,\ 1$ |
| 3 | $0,\ \pm\sqrt{3/5} \approx \pm 0.7746$ | $\frac{8}{9},\ \frac{5}{9},\ \frac{5}{9}$ |

- Con $k$ puntos, la regla es **exacta para polinomios de grado $2k - 1$**. Con 2 puntos, para cúbicas, igual que Simpson, que necesita 3 puntos.
- Los lugares $u_i$ son las raíces de los *polinomios de Legendre*; por eso el método se llama **Gauss-Legendre**.

## 7. El código mínimo

Dos funciones, una por cada regla. Ambas calculan el centro y la mitad del intervalo, ubican los puntos de Gauss con el cambio de variable (paso 1) y suman los valores con sus pesos (paso 2).

## 8. Pruébalo

Pulsa **Ejecutar**. Luego integra una cúbica con solo 2 puntos: `gauss_2_puntos(lambda x: x**3 + x**2, 0, 2)`. El valor exacto es $4 + \frac{8}{3} = 6.6667$: ¿lo da? Prueba ahora con $x^4$ en $[0, 2]$ (exacto: $6.4$): ¿por qué ya no es exacto con 2 puntos, pero sí con 3?

## 9. ¿Cuándo falla?

- **Necesita la función, no datos.** Los puntos de Gauss caen en lugares como $t = 2.5359$ h: si solo tienes mediciones cada 2 horas, no sirve. Para datos están el [trapecio](../trapecio/) y [Simpson](../simpson-1-3/).
- **Funciones no suaves**: con saltos o esquinas, la ventaja desaparece. Se divide el intervalo en tramos en las esquinas y se aplica Gauss en cada uno.
- **Sin una estimación del error a mano.** Con el trapecio se compara con el doble de tramos; con Gauss, los puntos de 3 no sirven para 4. Las librerías usan variantes (Gauss-Kronrod) que reutilizan puntos y estiman el error.
- **Singularidades**: funciones que se disparan en un extremo necesitan variantes especiales de Gauss.

## 10. En el software real

- **Elementos finitos**: los programas que simulan puentes, autos o prótesis integran en millones de elementos pequeños con 2 o 3 "puntos de Gauss" por dirección.
- **SciPy**: `scipy.integrate.quad` usa una variante (Gauss-Kronrod, de la librería QUADPACK), y `numpy.polynomial.legendre.leggauss(k)` entrega los puntos y pesos para cualquier $k$.

## 11. Compáralo

Panel solar (exacto: $7.6394$ kWh):

| Método | Evaluaciones | Error |
|---|---|---|
| [Trapecio](../trapecio/), 2 tramos | 3 | 1.64 |
| [Simpson 1/3](../simpson-1-3/), 2 tramos | 3 | 0.36 |
| Gauss, 3 puntos | 3 | 0.0053 |
| Simpson 1/3, 12 tramos | 13 | 0.0002 |
| Gauss, 4 puntos | 4 | 0.00006 |

| | Newton-Cotes (trapecio, Simpson) | Gauss |
|---|---|---|
| Dónde evalúa | Puntos igualmente espaciados | Lugares elegidos (raíces de Legendre) |
| Sirve con datos medidos | Sí | No |
| Exacto hasta grado (con $k$ puntos) | $k - 1$ o $k$ | $2k - 1$ |

## 12. Practica y resume

**Resumen:** la cuadratura de Gauss elige dónde evaluar la función y cuánto pesa cada valor, para que $k$ puntos integren exactamente polinomios de grado $2k - 1$. Con muy pocas evaluaciones logra una precisión que las reglas equiespaciadas necesitan muchos puntos para alcanzar. A cambio, necesita poder evaluar la función donde quiera: no sirve para datos medidos.

**Autoevaluación**
1. Lleva el intervalo $[2, 4]$ a $[-1, 1]$: ¿qué $t$ corresponden a $u = \pm\frac{1}{\sqrt{3}}$?
2. Calcula $\int_0^2 x^3\,dx$ con Gauss de 2 puntos y comprueba que da exacto ($4$).
3. Tienes mediciones de un sensor cada minuto. ¿Usarías Gauss? ¿Por qué?
