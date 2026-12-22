---
title: Derivada intuitiva
description: La derivada como pendiente, qué tan rápido cambia algo en un instante, sin fórmulas de memoria.
unidad: u00-nivelacion
orden: 4
borrador: false
idea: La derivada es la pendiente de una curva en un punto; se obtiene uniendo ese punto con otro cada vez más cercano y viendo a qué número se acerca la pendiente.
formula: f'(x) \approx \frac{f(x + h) - f(x)}{h} \quad \text{con } h \text{ muy pequeño}
codigo: u00_derivada.py
aplicaciones:
  - velocidad-en-gps
  - verificar-gradientes
referencias:
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: FVw3Az3QVbs
    titulo: "Derivada: Interpretación Geométrica y Definición"
    canal: "Angeles Dejarano"
---

## 1. El problema

Viajas de una ciudad a otra: 120 km en 2 horas. Tu velocidad **promedio** fue 60 km/h. Pero el velocímetro no muestra el promedio: muestra la velocidad **en este instante**, que pudo ser 90 km/h en la autopista o 0 en un semáforo.

¿Cómo se calcula "qué tan rápido cambia algo en un instante"? Esa idea es la **derivada**, y aparece en Newton-Raphson, en las ecuaciones diferenciales y en casi todo el curso.

## 2. La idea en una frase

La derivada es la pendiente de una curva en un punto; se obtiene uniendo ese punto con otro cada vez más cercano y viendo a qué número se acerca la pendiente.

## 3. Analogía

Subes una colina. La **pendiente** dice cuántos metros subes por cada metro que avanzas. En un tramo largo, mides un promedio. Si quieres la pendiente justo donde pisas, mides un tramo cada vez más corto: 10 metros, 1 metro, 10 centímetros… El número al que te acercas es la pendiente en ese punto.

## 4. Míralo

Mueve el control **Paso**. La curva punteada es $f(x) = x^2$. La recta une el punto $(1, 1)$ con otro punto de la curva, $h$ unidades más a la derecha. Al achicar $h$ (1, 0.5, 0.25, 0.1, 0.01), la recta gira y su pendiente baja: 3, 2.5, 2.25, 2.1, 2.01. En el último paso la recta solo **toca** la curva: es la tangente, con pendiente exactamente 2.

## 5. A mano

Queremos la pendiente de $f(x) = x^2$ en $x = 1$.

**Paso 1. Cuánto sube la función** entre $x = 1$ y $x = 1 + h$: $f(1 + h) - f(1)$.

**Paso 2. Cuánto avanzamos:** $h$.

**Paso 3. Pendiente = subida / avance.**

| $h$ | Segundo punto | Subida | Pendiente |
|---|---|---|---|
| 1 | $(2, 4)$ | $4 - 1 = 3$ | $3 / 1 = 3$ |
| 0.5 | $(1.5, 2.25)$ | $2.25 - 1 = 1.25$ | $1.25 / 0.5 = 2.5$ |
| 0.1 | $(1.1, 1.21)$ | $0.21$ | $0.21 / 0.1 = 2.1$ |
| 0.01 | $(1.01, 1.0201)$ | $0.0201$ | $2.01$ |

**Paso 4. ¿A qué se acerca?** La pendiente se acerca a **2**. Esa es la derivada de $x^2$ en $x = 1$, y se escribe $f'(1) = 2$.

**¿Por qué exactamente 2?** Si haces la cuenta con letras: $\dfrac{(1 + h)^2 - 1}{h} = \dfrac{2h + h^2}{h} = 2 + h$. Cuando $h$ se hace cero, queda 2. En general, la derivada de $x^2$ es $2x$.

## 6. La fórmula

$$
f'(x) \approx \frac{f(x + h) - f(x)}{h}
$$

con $h$ muy pequeño.

- $f'(x)$: la derivada de $f$ en $x$ (se lee "efe prima de equis"). También se escribe $\dfrac{df}{dx}$.
- $f(x + h) - f(x)$: cuánto cambia la función (la subida).
- $h$: cuánto cambia $x$ (el avance).
- Si la derivada es **positiva**, la función sube; si es **negativa**, baja; si es **cero**, está plana (una cima, un valle o un descanso).

Algunas derivadas que verás en el curso:

| $f(x)$ | $f'(x)$ |
|---|---|
| $x^2$ | $2x$ |
| $x^3$ | $3x^2$ |
| $e^x$ | $e^x$ |
| $\sin x$ | $\cos x$ |

## 7. El código mínimo

`pendiente` hace los tres pasos de la sección 5: *paso 1* calcula la subida, *paso 2* el avance y *paso 3* divide. El `for` final (*paso 4*) prueba valores de `h` cada vez más pequeños.

## 8. Pruébalo

Ejecuta el código. Después cambia `pendiente(f, 1, h)` por `pendiente(f, 3, h)`. ¿A qué número se acerca? ¿Coincide con $2x$ para $x = 3$? Luego cambia la función a `return x * x * x` y busca la derivada en $x = 2$ (debería acercarse a $3 \cdot 2^2 = 12$).

## 9. ¿Cuándo falla?

- **$h = 0$:** dividir entre cero no está permitido. La derivada es a lo que **se acerca** la pendiente, nunca se calcula con $h = 0$ directamente.
- **$h$ demasiado pequeño en la computadora:** con $h = 10^{-15}$ la computadora pierde cifras y el resultado empeora; lo verás en la lección de [redondeo y truncamiento](../redondeo-y-truncamiento/).
- **Esquinas:** la función $|x|$ tiene una punta en $x = 0$; desde la izquierda la pendiente es $-1$ y desde la derecha $+1$. Ahí no hay derivada.

## 10. En el software real

- **Velocidad en el GPS:** el celular conoce tu posición cada segundo; la velocidad que muestra es la distancia entre dos posiciones dividida entre el tiempo: una derivada con $h = 1$ segundo.
- **Inteligencia artificial:** entrenar una red neuronal es bajar por una "colina" de error usando su derivada (el gradiente) para saber hacia dónde bajar.
- **Física de videojuegos:** la velocidad es la derivada de la posición y la aceleración es la derivada de la velocidad.

## 11. Compáralo

| | Pendiente promedio | Derivada |
|---|---|---|
| Puntos | Dos, separados | Uno (el otro se acerca hasta casi tocarlo) |
| Ejemplo | 120 km en 2 h = 60 km/h | Lo que marca el velocímetro ahora |
| Geometría | Recta secante (corta la curva en dos puntos) | Recta tangente (la toca en uno) |

## 12. Practica y resume

**Resumen:** la derivada mide qué tan rápido cambia una función en un punto. Es la pendiente de la recta tangente, y se aproxima con $\dfrac{f(x + h) - f(x)}{h}$ usando un $h$ pequeño. Si es positiva la función sube; si es negativa, baja.

**Autoevaluación**
1. Calcula la pendiente entre $x = 2$ y $x = 2.1$ para $f(x) = x^2$. ¿A qué número crees que se acerca?
2. Si la derivada de una función en un punto es 0, ¿qué forma tiene la curva ahí?
3. Un auto recorre 30 m en 2 s. ¿Su velocidad en el segundo 1 fue necesariamente 15 m/s? ¿Por qué?
