---
title: Funciones y gráficas
description: Qué es f(x), cómo se lee una gráfica y qué significa que una función tenga una raíz.
unidad: u00-nivelacion
orden: 3
borrador: false
idea: Una función es una máquina que recibe un número x y devuelve otro, f(x); su gráfica dibuja todos esos pares, y una raíz es un x donde la gráfica toca el eje horizontal.
formula: 'f(x) = x^2 - 4, \qquad \text{raíz: } f(x) = 0'
codigo: u00_funciones.py
aplicaciones:
  - degradados-y-animacion
  - busqueda-binaria
referencias:
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: -PwJPVZkipg
    titulo: "¿Qué es una función? GRAFICAR UNA FUNCIÓN LINEAL"
    canal: "TICMAS Educación"
---

## 1. El problema

Lanzas una pelota hacia arriba. Su altura depende del tiempo: al principio sube, luego baja y en algún momento toca el suelo. ¿En qué instante exacto llega al suelo?

Para responder preguntas así necesitamos dos ideas: **función** (una regla que convierte el tiempo en altura) y **raíz** (el momento en que la altura vale cero). La [Unidad 2](../biseccion/) completa trata de encontrar raíces.

## 2. La idea en una frase

Una función es una máquina que recibe un número $x$ y devuelve otro, $f(x)$; su gráfica dibuja todos esos pares, y una **raíz** es un $x$ donde la gráfica toca el eje horizontal.

## 3. Analogía

Una máquina expendedora: metes un código (la entrada $x$) y sale un producto (la salida $f(x)$). La misma entrada siempre da la misma salida. La "regla" de la máquina es la función.

La gráfica es como un mapa de alturas a lo largo de un camino: hacia la derecha avanzas ($x$) y la curva dice a qué altura estás ($f(x)$). Las raíces son los puntos donde el camino cruza el nivel del mar.

## 4. Míralo

Mueve el control **Paso**. Calculamos $f(x) = x^2 - 4$ para $x = -3, -2, \dots, 3$ y cada valor se convierte en un punto $(x, f(x))$. Los puntos van formando la curva punteada. En $x = -2$ y $x = 2$ el punto cae **sobre** el eje: son las raíces.

## 5. A mano

**Paso 1. Elegir valores de $x$:** $-3, -2, -1, 0, 1, 2, 3$.

**Paso 2. Calcular $f(x)$** reemplazando $x$ en la regla. Cuidado con los negativos: $(-3)^2 = 9$, porque menos por menos es más.

| $x$ | Cuenta | $f(x)$ | ¿Dónde queda el punto? |
|---|---|---|---|
| $-3$ | $(-3)^2 - 4 = 9 - 4$ | 5 | Arriba del eje |
| $-2$ | $(-2)^2 - 4 = 4 - 4$ | 0 | **Sobre el eje: raíz** |
| $-1$ | $(-1)^2 - 4 = 1 - 4$ | $-3$ | Abajo |
| $0$ | $0 - 4$ | $-4$ | Abajo (el punto más bajo) |
| $1$ | $1 - 4$ | $-3$ | Abajo |
| $2$ | $4 - 4$ | 0 | **Sobre el eje: raíz** |
| $3$ | $9 - 4$ | 5 | Arriba |

**Paso 3. Mirar el signo.** Entre $x = -3$ (positivo) y $x = -1$ (negativo) la función cambió de signo: tuvo que cruzar el eje en algún lugar en medio. Esa observación es la base del [método de bisección](../biseccion/).

## 6. La fórmula

$$
f(x) = x^2 - 4, \qquad \text{raíz: } f(x) = 0
$$

- $x$: la **entrada** (variable independiente). Se dibuja en el eje horizontal.
- $f(x)$: la **salida** (se lee "efe de equis"). Se dibuja en el eje vertical. A veces se escribe $y = f(x)$.
- **Raíz** (o cero): un valor de $x$ que hace $f(x) = 0$. Aquí, $x = 2$ y $x = -2$, porque $2^2 - 4 = 0$.
- **Positiva/negativa**: si $f(x) > 0$ el punto está arriba del eje; si $f(x) < 0$, abajo.

Encontrar raíces sirve para **resolver ecuaciones**: "¿cuándo la pelota llega al suelo?" es "¿cuándo altura$(t) = 0$?".

## 7. El código mínimo

`f` es la función escrita en Python: `def f(x): return x**2 - 4`. El `for` recorre los $x$ (*paso 1*), calcula $f(x)$ (*paso 2*) y el `if`/`elif`/`else` mira el signo (*paso 3*), igual que la tabla de la sección 5.

## 8. Pruébalo

Ejecuta el código. Después cambia la función por `x**2 - 2`. ¿Hay algún $x$ entero donde $f(x)$ sea exactamente 0? ¿Entre qué enteros cambia de signo? (La raíz es $\sqrt{2} \approx 1.414$: ningún entero la alcanza; para eso existen los métodos de la Unidad 2.)

## 9. ¿Cuándo falla?

- **Olvidar los paréntesis con negativos:** $-3^2$ vale $-9$ (primero la potencia), pero $(-3)^2$ vale $9$. En Python pasa lo mismo: `-3**2` da `-9`.
- **Pocos puntos:** si solo miras $x = -3$ y $x = 3$, los dos dan 5 y no ves que en medio la función baja y cruza el eje dos veces.
- **Funciones sin raíces:** $x^2 + 4$ nunca vale 0: siempre está arriba del eje.
- **Confundir $f(x) = 0$ con $x = 0$:** la raíz es el $x$ que hace cero a la función, no el punto $x = 0$.

## 10. En el software real

- **Animaciones y degradados:** una animación "suave" en una web usa una función que convierte el tiempo (de 0 a 1) en progreso (de 0 a 1); su gráfica decide si empieza lento o rápido.
- **Búsqueda binaria:** buscar dónde una lista ordenada pasa de "menor" a "mayor" es buscar un cambio de signo, la misma idea del paso 3.
- **Hojas de cálculo:** la herramienta "buscar objetivo" de Excel encuentra el valor de una celda que hace que otra valga un número dado: es encontrar una raíz.

## 11. Compáralo

| Forma de describir una función | Ventaja | Desventaja |
|---|---|---|
| Fórmula: $x^2 - 4$ | Exacta y corta | Difícil de "ver" |
| Tabla de valores | Fácil de calcular | Solo algunos puntos |
| Gráfica | Se ven las raíces y la forma | Poco precisa para leer valores |
| Código: `def f(x)` | La computadora la evalúa donde quieras | Hay que programarla |

## 12. Practica y resume

**Resumen:** una función convierte cada entrada $x$ en una salida $f(x)$. Su gráfica dibuja los pares $(x, f(x))$. Una raíz es un $x$ con $f(x) = 0$: el punto donde la curva toca el eje horizontal. Si la función cambia de signo entre dos puntos, hay una raíz en medio.

**Autoevaluación**
1. Calcula $f(-1.5)$ para $f(x) = x^2 - 4$. ¿El punto está arriba o abajo del eje?
2. ¿Cuáles son las raíces de $g(x) = x^2 - 9$?
3. Si $f(1) = -2$ y $f(2) = 3$, ¿qué puedes asegurar sobre una raíz?
