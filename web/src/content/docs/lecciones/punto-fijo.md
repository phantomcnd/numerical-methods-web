---
title: Método del punto fijo
description: Encontrar la raíz reescribiendo la ecuación como x = g(x) y aplicando g una y otra vez hasta que el valor deja de cambiar.
unidad: u02-raices
orden: 3
borrador: false
idea: Escribe la ecuación como x = g(x), mete un número en g, y vuelve a meter lo que sale, hasta que deje de cambiar.
formula: x_{n+1} = g(x_n)
codigo: u02_punto_fijo.py
aplicaciones:
  - pagerank
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: Ki-LK5vuDyg
    titulo: "Método De Punto Fijo - Métodos Numéricos [Ejemplo]"
    canal: "Fisica Ciencia"
---

## 1. El problema

Google quería ordenar páginas web por importancia. Su regla: *una página es importante si la enlazan páginas importantes*. Pero entonces, para saber cuán importante es una página, hay que saber cuán importantes son las otras… que a su vez dependen de esta.

¿Cómo se calcula algo que **depende de sí mismo**? Se empieza con una suposición cualquiera, se aplica la regla y se repite hasta que el resultado deja de cambiar. Ese valor que ya no cambia se llama **punto fijo**.

## 2. La idea en una frase

Escribe la ecuación como $x = g(x)$, mete un número en $g$, y vuelve a meter lo que sale, hasta que deje de cambiar.

## 3. Analogía

Pon una calculadora en radianes, escribe cualquier número y pulsa la tecla **cos** muchas veces seguidas. Después de unas 40 veces la pantalla se queda quieta en $0.739085$.

Ese número es especial: $\cos(0.739085) = 0.739085$. Lo que entra es igual a lo que sale. Encontraste, sin ninguna fórmula, la solución de la ecuación $\cos(x) = x$.

## 4. Míralo

Aquí hay dos líneas fijas: la curva $g(x)$ y la diagonal punteada $y = x$. El punto fijo es **donde se cruzan**, porque ahí $g(x) = x$.

Mueve el control **Paso** y sigue el camino de color, que tiene forma de telaraña: desde la diagonal **sube o baja** hasta la curva (eso es calcular $g(x)$) y luego va **de lado** hasta la diagonal (eso es usar la salida como nueva entrada). Cada vuelta queda más cerca del cruce.

## 5. A mano

Queremos la raíz de $x^3 + 4x^2 - 10 = 0$, la misma de la bisección.

**Paso 0. Despejar $x$.** Hay muchas formas; usamos esta:
$$
x^3 + 4x^2 = 10 \;\Rightarrow\; x^2\,(x + 4) = 10 \;\Rightarrow\; x = \sqrt{\frac{10}{4 + x}}
$$
Así que $g(x) = \sqrt{\dfrac{10}{4 + x}}$. Empezamos en $x_0 = 1.5$.

**Iteración 1**
1. Aplicar $g$: $x_1 = g(1.5) = \sqrt{\frac{10}{5.5}} = \sqrt{1.818182} = 1.348400$
2. Cuánto se movió: $|1.348400 - 1.5| = 0.151600$
3. La salida $1.348400$ es la próxima entrada.

**Iteración 2**
1. $x_2 = g(1.348400) = \sqrt{\frac{10}{5.348400}} = 1.367376$
2. Se movió $0.018977$

| Iteración | x | g(x) | cambio |
|---|---|---|---|
| 1 | 1.5 | 1.348400 | 0.151600 |
| 2 | 1.348400 | 1.367376 | 0.018977 |
| 3 | 1.367376 | 1.364957 | 0.002419 |
| 4 | 1.364957 | 1.365265 | 0.000308 |

En la iteración 4 el cambio es menor que $0.001$: paramos. Raíz ≈ $1.36526$, en solo **4** iteraciones.

Fíjate en el cambio: $0.15 \to 0.019 \to 0.0024 \to 0.0003$. Cada vez es unas **8 veces menor**. Eso no es casualidad: lo explica la sección 6.

## 6. La fórmula

$$
x_{n+1} = g(x_n)
$$

- $x_n$: la aproximación actual (el subíndice $n$ es el número de la iteración: $x_0$, $x_1$, $x_2$…).
- $g$: la función que obtuvimos al despejar $x$ de la ecuación original.
- $x_{n+1}$: la siguiente aproximación, simplemente lo que sale de $g$.

**¿Cuándo funciona?** Depende de la **pendiente** de $g$ cerca del punto fijo, que se escribe $g'(x)$:

- Si $|g'(x)| < 1$, cada paso **achica** el error: el método converge. Aquí $|g'| \approx 0.13$, por eso el error se divide por unas 8 en cada paso.
- Si $|g'(x)| > 1$, cada paso **agranda** el error: el método se aleja.

## 7. El código mínimo

Es el esqueleto más corto de toda la unidad: aplicar $g$, medir cuánto se movió y repetir. Cada comentario indica el paso de la sección 5.

Todo el trabajo difícil está en el **paso 0**, fuera del bucle: elegir un buen despeje $g(x)$.

## 8. Pruébalo

Pulsa **Ejecutar**. Después cambia la función `g` por un despeje distinto de la misma ecuación:

```python
def g(x):
    return x - x**3 - 4 * x**2 + 10
```

Antes de ejecutar, **predice**: ¿llegará a 1.365? Pulsa **Ejecutar** y mira el mensaje. La sección 9 explica qué pasó.

## 9. ¿Cuándo falla?

- **Un mal despeje hace que diverja.** Con $g(x) = x - x^3 - 4x^2 + 10$, que también sale de la misma ecuación, los valores son $1.5 \to -0.875 \to 6.73 \to -469.7 \to \dots$ y se disparan, hasta que Python se rinde con `OverflowError: Result too large` (el número es demasiado grande para la computadora). Su pendiente cerca de la raíz es $|g'| \approx 15.5$, mucho mayor que 1.
- **El despeje puede no estar definido.** $g(x) = \sqrt{10/(4+x)}$ no existe para $x < -4$: si empiezas ahí, el programa falla.
- **Puede no terminar nunca.** La versión mínima no tiene límite de iteraciones: si los valores oscilan sin dispararse, el bucle sigue para siempre (en el editor, usa **Detener**). La versión de la librería (`matg.raices.punto_fijo_tabla`) se detiene y avisa después de un máximo de iteraciones.

## 10. En el software real

- **PageRank**: la importancia de cada página se calcula aplicando una y otra vez la regla *"importancia = suma de la importancia de quienes te enlazan"* hasta que los valores dejan de cambiar. Es una iteración de punto fijo con millones de incógnitas a la vez.
- La misma idea aparece en los métodos de Jacobi y Gauss-Seidel para sistemas de ecuaciones (Unidad 3) y en muchos cálculos de "estado estable".

## 11. Compáralo

Misma ecuación, tolerancia $0.001$:

| | [Bisección](../biseccion/) | [Falsa posición](../falsa-posicion/) | Punto fijo |
|---|---|---|---|
| Iteraciones | 10 | 6 | 4 |
| ¿Necesita cambio de signo? | Sí | Sí | No |
| ¿Siempre converge? | Sí | Sí | Solo si $\lvert g'\rvert < 1$ cerca de la raíz |
| Lo difícil | Nada | Nada | Elegir el despeje $g(x)$ |

El [método de Newton-Raphson](../newton-raphson/) es, en el fondo, un punto fijo con un despeje elegido de forma muy inteligente.

## 12. Practica y resume

**Resumen:** el punto fijo reescribe $f(x) = 0$ como $x = g(x)$ y aplica $g$ una y otra vez. Funciona si la pendiente de $g$ cerca de la raíz es menor que 1 en valor absoluto; cuanto más pequeña, más rápido. Con un mal despeje, se aleja.

**Autoevaluación**
1. ¿Por qué el punto donde la curva $g(x)$ cruza la diagonal $y = x$ es la solución?
2. Escribe otro despeje $x = g(x)$ para $x^2 - 2 = 0$. ¿Cuál es su punto fijo?
3. Si en cada iteración el error se multiplica por $0.5$, ¿cuántas iteraciones hacen falta para reducirlo de $1$ a menos de $0.001$?
