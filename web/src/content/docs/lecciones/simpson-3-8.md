---
title: Regla de Simpson 3/8
description: Integrar con una cúbica cada tres tramos; sirve sobre todo para completar Simpson 1/3 cuando el número de tramos es impar.
unidad: u05-integracion
orden: 3
borrador: false
idea: Pasa una cúbica cada cuatro puntos (tres tramos); es la pieza que falta cuando los tramos son impares.
formula: \int_a^b f(x)\,dx \approx \frac{3h}{8}\left[f_0 + 3f_1 + 3f_2 + 2f_3 + \dots + 3f_{n-1} + f_n\right]
codigo: u05_simpson_38.py
aplicaciones:
  - arquitectura-naval
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: oJvfW-f49Zc
    titulo: "Regla de Simpson 3/8"
    canal: "MatematicAlpha USB"
---

## 1. El problema

[Simpson 1/3](../simpson-1-3/) es excelente, pero exige un número **par** de tramos. Imagina que el panel solar se midió cada 2.4 horas: $t = 0, 2.4, 4.8, 7.2, 9.6, 12$. Son 6 mediciones y **5 tramos**. Simpson 1/3 no se puede usar y el [trapecio](../trapecio/) se equivoca en $0.25$ kWh.

¿Hay alguna regla del mismo estilo que cubra una cantidad **impar** de tramos?

## 2. La idea en una frase

Pasa una cúbica cada cuatro puntos (tres tramos); es la pieza que falta cuando los tramos son impares.

## 3. Analogía

Embaldosas un pasillo con baldosas dobles, que cubren 2 metros cada una. Si el pasillo mide 5 metros, sobra un hueco. La solución es tener también una **baldosa triple**: una doble y una triple cubren $2 + 3 = 5$ metros. Simpson 1/3 es la baldosa de 2 tramos y Simpson 3/8 la de 3. Combinándolas se cubre cualquier número de tramos desde 2.

## 4. Míralo

Mueve el control **Paso**. Cada cúbica (línea gruesa) cubre **tres** tramos y pasa por cuatro puntos. Con 3 tramos hay una sola cúbica (error $0.15$); con 6 tramos, dos cúbicas (error $0.0077$); con 12, cuatro (error $0.0005$).

## 5. A mano

Los 7 puntos del panel, $h = 2$, 6 tramos (múltiplo de 3):

| $t$ (h) | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| $P(t)$ | 0 | 0.5 | 0.8660 | 1 | 0.8660 | 0.5 | 0 |
| peso | 1 | 3 | 3 | 2 | 3 | 3 | 1 |

**Paso 1**, $h = 2$. **Paso 2**, los pesos: $1$ en los extremos, $2$ en los puntos donde una cúbica termina y empieza la otra (aquí, $t = 6$), y $3$ en los demás.

$$
\begin{aligned}
\text{suma} &= 0 + 3(0.5) + 3(0.8660) + 2(1) + 3(0.8660) + 3(0.5) + 0\\
&= 1.5 + 2.5981 + 2 + 2.5981 + 1.5 = 10.1962
\end{aligned}
$$

**Paso 3**, multiplicar por $\frac{3h}{8} = \frac{6}{8} = 0.75$:

$$
\text{Energía} \approx 0.75 \times 10.1962 = 7.6471 \text{ kWh}
$$

Error: $0.0077$. Es bueno, pero **peor** que Simpson 1/3 con los mismos puntos ($0.0033$). La cúbica no gana precisión sobre la parábola: las dos son exactas hasta grado 3 y tienen errores del mismo tipo.

**El caso de 5 tramos** ($h = 2.4$): Simpson 1/3 en los dos primeros tramos, de $0$ a $4.8$, y Simpson 3/8 en los tres últimos, de $4.8$ a $12$. Resultado: $7.6526$ kWh, con error $0.013$. El trapecio con los mismos datos se equivoca en $0.25$, **19 veces más**.

## 6. La fórmula

$$
\begin{aligned}
\int_a^b f(x)\,dx \approx \frac{3h}{8}\big[&f_0 + 3f_1 + 3f_2 + 2f_3 + 3f_4 + 3f_5\\
&+ 2f_6 + \dots + 3f_{n-1} + f_n\big]
\end{aligned}
$$

- $n$ debe ser **múltiplo de 3**; $h = \frac{b - a}{n}$.
- El nombre viene del factor $\frac{3h}{8}$. Para una sola cúbica: $\frac{3h}{8}(f_0 + 3f_1 + 3f_2 + f_3)$.
- **Error**: aproximadamente $-\frac{(b - a)\,h^4}{80} f^{(4)}$. Es del mismo orden que Simpson 1/3 ($h^4$), pero con una constante más grande: $\frac{1}{80}$ contra $\frac{1}{180}$.

## 7. El código mínimo

`simpson_38` revisa que los tramos sean múltiplo de 3, calcula $h$ (paso 1), suma cada punto con su peso, $2$ si su número es múltiplo de 3 y $3$ si no (paso 2), y multiplica por $\frac{3h}{8}$ (paso 3).

## 8. Pruébalo

Pulsa **Ejecutar**. Prueba con `9` y con `12` tramos. Después escribe una función `simpson_combinado(f, a, b, n)` que, si `n` es par, use Simpson 1/3, y si es impar, use Simpson 1/3 en los primeros `n - 3` tramos y Simpson 3/8 en los últimos 3 (pista: el punto de unión es `a + (n - 3) * h`). Compruébala con `n = 5`: debería dar $7.6526$.

## 9. ¿Cuándo falla?

- **Necesita tramos iguales y en múltiplos de 3.** Por sí sola es menos flexible que Simpson 1/3.
- **No es más precisa que Simpson 1/3**: con los mismos puntos suele ser algo peor. Su valor está en **combinarla**, no en reemplazar a la 1/3.
- **Los mismos límites que toda regla de Newton-Cotes**: la curva debe ser suave, y los datos con ruido no ganan precisión con reglas más finas.
- **Subir el grado no sirve para siempre**: las reglas con polinomios de grado 8 o más tienen pesos **negativos**, que amplifican el redondeo. Por eso se usan reglas de grado bajo compuestas (muchas piezas pequeñas).

## 10. En el software real

- **Arquitectura naval**: para calcular el agua que desplaza un casco, se mide su ancho en secciones igualmente espaciadas y se integra con las reglas de Simpson, que en ese oficio se llaman "primera" (1/3) y "segunda" (3/8) regla.
- **SciPy**: `scipy.integrate.simpson` resuelve el problema del número impar de tramos con una corrección especial en el último tramo, en la misma línea que la combinación 1/3 + 3/8.

## 11. Compáralo

Panel solar (exacto: $7.6394$ kWh):

| Datos | [Trapecio](../trapecio/) | [Simpson 1/3](../simpson-1-3/) | Simpson 3/8 | Combinación |
|---|---|---|---|---|
| 6 tramos | 7.4641 | **7.6427** | 7.6471 | — |
| 5 tramos | 7.3864 | no se puede | no se puede | **7.6526** |
| 9 tramos | 7.5617 | no se puede | 7.6409 | **7.6403** |

## 12. Practica y resume

**Resumen:** Simpson 3/8 pasa una cúbica cada tres tramos y suma $\frac{3h}{8}[f_0 + 3f_1 + 3f_2 + 2f_3 + \dots + f_n]$. Es tan exacta como Simpson 1/3 en teoría (hasta grado 3, error $\propto h^4$), pero algo menos en la práctica. Su papel principal es completar Simpson 1/3 cuando el número de tramos es impar.

**Autoevaluación**
1. ¿Con qué combinación de reglas integrarías datos con 7 tramos iguales?
2. Calcula $\int_0^3 x^3\,dx$ con una sola cúbica de Simpson 3/8 ($h = 1$). ¿Da el valor exacto, $\frac{81}{4}$?
3. ¿Por qué no conviene usar una regla con un polinomio de grado 10 para todos los puntos?
