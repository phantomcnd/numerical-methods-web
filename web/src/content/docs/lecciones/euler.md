---
title: Método de Euler
description: Simular cómo cambia algo con el tiempo a partir de una regla de cambio (una ecuación diferencial), avanzando paso a paso en línea recta.
unidad: u06-edo
orden: 1
borrador: false
idea: Si sabes qué tan rápido cambia algo ahora, avanza un pasito en línea recta con esa rapidez y vuelve a preguntar.
formula: y_{i+1} = y_i + h\, f(t_i, y_i)
codigo: u06_euler.py
aplicaciones:
  - fisica-por-fotograma
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: xq8OOYGniis
    titulo: "Ejemplo del método de Euler para resolver un PVI de EDO's de orden 1 | | UPV"
    canal: "Universitat Politècnica de València - UPV"
---

## 1. El problema

Sirves un café a $90$ °C en una sala a $20$ °C. La física dice cómo se enfría: **cuanto más caliente está respecto de la sala, más rápido pierde calor**. En fórmula (la ley de enfriamiento de Newton):

$$
T' = -0.1\,(T - 20)
$$

$T'$ es la rapidez con que cambia la temperatura, en °C por minuto. A los 90 °C, $T' = -0.1 \cdot 70 = -7$: baja 7 grados por minuto. ¿Qué temperatura tendrá a los 10 minutos?

Una ecuación que habla de la **rapidez de cambio** se llama **ecuación diferencial ordinaria** (EDO). No da la temperatura directamente, sino una regla para su cambio. Esta EDO en particular tiene solución con fórmula, $T = 20 + 70e^{-0.1t}$, que usaremos para medir el error. La mayoría de las EDO reales (clima, epidemias, órbitas) **no** tienen fórmula: hay que simularlas paso a paso.

Usaremos este café en toda la unidad.

## 2. La idea en una frase

Si sabes qué tan rápido cambia algo ahora, avanza un pasito en línea recta con esa rapidez y vuelve a preguntar.

## 3. Analogía

Caminas de noche por un cerro con una linterna que solo ilumina tus pies. Miras hacia dónde baja el suelo **justo donde estás** y das un paso en esa dirección. Vuelves a mirar y das otro. Si los pasos son cortos, sigues bien el camino; si das saltos largos, te sales del sendero, porque el terreno cambió mientras saltabas.

## 4. Míralo

Mueve el control **Paso**. Cada tramo recto usa la pendiente del **inicio** del paso y avanza 2 minutos. La curva punteada es la temperatura exacta. Como el enfriamiento se va frenando, la recta del inicio siempre baja **más de la cuenta**, y el error se acumula: a los 10 minutos, Euler dice $42.94$ °C y la verdad es $45.75$ °C.

## 5. A mano

Partimos de $t = 0$, $T = 90$, con pasos de $h = 2$ minutos.

**Paso 1** (de 0 a 2 min). Pendiente donde estamos: $f = -0.1(90 - 20) = -7$. Avanzar recto: $T = 90 + 2(-7) = 76$. El reloj marca 2 min.

**Paso 2** (de 2 a 4 min). Pendiente: $-0.1(76 - 20) = -5.6$. $T = 76 + 2(-5.6) = 64.8$.

**Paso 3**: pendiente $-0.1(64.8 - 20) = -4.48$, así que $T = 64.8 - 8.96 = 55.84$.

| $t$ (min) | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| Euler | 90 | 76 | 64.8 | 55.84 | 48.67 | 42.94 |
| Exacta | 90 | 77.31 | 66.92 | 58.42 | 51.45 | 45.75 |

El error al final es de $2.8$ °C. Con pasos de 1 minuto baja a $1.3$, y con medio minuto a $0.66$: **la mitad del paso, la mitad del error**.

## 6. La fórmula

$$
y_{i+1} = y_i + h\, f(t_i, y_i),
\qquad t_{i+1} = t_i + h
$$

- La EDO se escribe $y' = f(t, y)$: la función $f$ dice la pendiente en cada momento $t$ y valor $y$. Aquí $f(t, T) = -0.1(T - 20)$.
- $y_0$: el **valor inicial** (90 °C). Sin él, la EDO tiene infinitas soluciones: una por cada temperatura de partida.
- $h$: el tamaño del paso. Es la recta tangente de la Unidad 1: los dos primeros términos de la serie de Taylor, $y(t + h) \approx y(t) + h\,y'(t)$.
- **Error**: el error acumulado al final es proporcional a $h$. Euler es un método de **orden 1**.

## 7. El código mínimo

En cada vuelta del bucle, `euler` calcula la pendiente donde está (paso 1), avanza en línea recta (paso 2) y adelanta el reloj (paso 3). Imprime cada temperatura con 4 decimales.

## 8. Pruébalo

Pulsa **Ejecutar** y compara con la tabla. Cambia a `euler(f, 0, 90, 1, 10)` (pasos de 1 minuto): ¿el resultado final se acerca a $45.75$? Ahora prueba pasos enormes: `euler(f, 0, 90, 25, 4)`. ¿Qué temperatura da en el primer paso? ¿Tiene sentido un café a $-85$ °C?

## 9. ¿Cuándo falla?

- **Pasos demasiado grandes: inestabilidad.** Con $h = 25$ min, el primer paso da $90 + 25(-7) = -85$ °C, y después oscila cada vez más lejos: $177.5$, $-216$… El método explota. Para esta EDO, Euler solo es estable si $h < 20$ (en general, si $h$ es menor que cierto límite que depende de qué tan rápido cambia el sistema).
- **El error se acumula**: cada paso parte de un valor que ya tiene error. En simulaciones largas, Euler se aleja cada vez más.
- **Es de orden 1**: para ganar una cifra exacta hay que hacer **10 veces** más pasos. [Runge-Kutta](../runge-kutta-4/) logra mucho más con el mismo trabajo.
- **Oscilaciones**: en resortes y órbitas, Euler hace crecer la energía y las oscilaciones aumentan en lugar de mantenerse (lo verás en la [última lección](../edo-segundo-orden/)).

## 10. En el software real

- **Videojuegos**: en cada fotograma, muchos motores de física actualizan velocidad y posición con un paso de Euler (en una variante más estable, la "semi-implícita"). Funciona porque el paso, $\frac{1}{60}$ de segundo, es muy pequeño.
- **Para resolver EDO en serio** se usan métodos de orden más alto, como `scipy.integrate.solve_ivp`. Euler se usa para entender y para casos muy simples.

## 11. Compáralo

Café a los 10 minutos (exacta: $45.7516$ °C), con pasos de 2 min:

| Método | Pendientes por paso | Resultado | Error | Orden |
|---|---|---|---|---|
| Euler | 1 | 42.9376 | 2.81 | 1 |
| [Taylor, 3 términos](../taylor-edo/) | 1 + derivada extra | 45.9518 | 0.20 | 2 |
| [Runge-Kutta 2](../runge-kutta-2/) | 2 | 45.9518 | 0.20 | 2 |
| [Runge-Kutta 4](../runge-kutta-4/) | 4 | 45.7520 | 0.0004 | 4 |

## 12. Practica y resume

**Resumen:** una EDO $y' = f(t, y)$ da la rapidez de cambio. El método de Euler parte del valor inicial y avanza con $y_{i+1} = y_i + h\,f(t_i, y_i)$: un paso recto con la pendiente del inicio. Es simple y fácil de entender, pero su error es proporcional a $h$ y se vuelve inestable si el paso es demasiado grande.

**Autoevaluación**
1. Haz dos pasos de Euler para $y' = y$, $y(0) = 1$, con $h = 0.5$. Compara con $e^1 \approx 2.718$.
2. Si con $h = 0.1$ el error final es $0.3$, ¿cuánto esperas con $h = 0.01$?
3. ¿Por qué un café a 90 °C no puede llegar a $-85$ °C en la realidad, pero sí en Euler?
