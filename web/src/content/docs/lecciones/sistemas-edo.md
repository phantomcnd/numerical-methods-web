---
title: Sistemas de EDO
description: Simular varias cantidades que cambian a la vez y dependen unas de otras, aplicando Runge-Kutta a todas juntas.
unidad: u06-edo
orden: 5
borrador: false
idea: Cuando varias cantidades se influyen entre sí, se avanzan todas juntas, como una lista, con el mismo método de siempre.
formula: \mathbf{u}' = \mathbf{f}(t, \mathbf{u}), \quad \mathbf{u}_{i+1} = \mathbf{u}_i + \frac{h}{6}(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)
codigo: u06_sistemas.py
aplicaciones:
  - modelos-de-epidemias
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: ZITyAj-vjZo
    titulo: "Sistemas de ecuaciones diferenciales ordinarias"
    canal: "luja13"
---

## 1. El problema

Una gripe llega a un colegio de 1000 estudiantes: el día 0 hay 10 enfermos y 990 sanos. ¿Cuándo habrá más enfermos a la vez? ¿Cuántos se librarán?

Aquí no hay **una** cantidad que cambia, sino **dos que dependen una de la otra**: los contagios dependen de cuántos sanos y cuántos enfermos se cruzan, y los enfermos aumentan con los contagios y disminuyen al recuperarse. El **modelo SIR** lo escribe así, con $S$ = sanos que pueden contagiarse e $I$ = enfermos:

$$
\begin{aligned}
S' &= -0.5\,\frac{S\,I}{1000}\\
I' &= 0.5\,\frac{S\,I}{1000} - 0.2\,I
\end{aligned}
$$

El $0.5$ mide qué tan contagiosa es la gripe y el $0.2$ qué tan rápido se recupera la gente (en promedio, en 5 días). Este sistema **no** tiene una fórmula para la solución: hay que simularlo.

## 2. La idea en una frase

Cuando varias cantidades se influyen entre sí, se avanzan todas juntas, como una lista, con el mismo método de siempre.

## 3. Analogía

Dos bailarines en pareja: cada paso de uno depende de dónde está el otro. Si uno se mueve primero y el otro después, se pisan. Tienen que moverse **al mismo tiempo**, cada uno mirando la posición actual del otro. En un sistema de EDO, todas las cantidades dan el paso juntas.

## 4. Míralo

Mueve el control **Paso**. La línea continua son los sanos ($S$), que bajan; la punteada, los enfermos ($I$), que suben hasta un pico y luego bajan. La línea vertical marca el día. El **pico** llega el día 17, con 237 enfermos a la vez. Al final, unos 106 estudiantes nunca se enferman.

## 5. A mano

La clave: $\mathbf{u} = [S, I]$ es una **lista**, y cada pendiente $\mathbf{k}$ también es una lista de dos números. RK4 se aplica igual que con un solo número, pero **componente por componente** (paso 1). Un día ($h = 1$), desde $[990, 10]$:

$$
\begin{aligned}
\text{contagios} &= 0.5 \cdot \frac{990 \cdot 10}{1000} = 4.95\\
\mathbf{k}_1 &= [-4.95,\ 4.95 - 0.2 \cdot 10] = [-4.95,\ 2.95]
\end{aligned}
$$

Para $\mathbf{k}_2$, medio paso con $\mathbf{k}_1$: $[990 - 2.475,\ 10 + 1.475] = [987.525,\ 11.475]$. Allí los contagios son $5.666$:

$$
\mathbf{k}_2 = [-5.666,\ 5.666 - 2.295] = [-5.666,\ 3.371]
$$

Igual se obtienen $\mathbf{k}_3 = [-5.768,\ 3.431]$ (medio paso con $\mathbf{k}_2$) y $\mathbf{k}_4 = [-6.609,\ 3.923]$ (paso completo con $\mathbf{k}_3$). El promedio pesado, para cada componente:

$$
\begin{aligned}
S &= 990 + \tfrac{1}{6}\big(-4.95 + 2(-5.666) + 2(-5.768) - 6.609\big) = 984.26\\
I &= 10 + \tfrac{1}{6}\big(2.95 + 2(3.371) + 2(3.431) + 3.923\big) = 13.41
\end{aligned}
$$

Paso 2, repetir día tras día. Los recuperados no hacen falta en el sistema: son $1000 - S - I$.

## 6. La fórmula

$$
\mathbf{u}' = \mathbf{f}(t, \mathbf{u}),
\qquad
\mathbf{u}_{i+1} = \mathbf{u}_i + \frac{h}{6}\,(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)
$$

- La **negrita** indica listas (vectores): $\mathbf{u} = [S, I]$, y $\mathbf{f}$ devuelve una lista con las dos pendientes.
- Las $\mathbf{k}$ se calculan como en [RK4](../runge-kutta-4/), sumando listas componente por componente.
- **Importante**: para calcular cada $\mathbf{k}$ se usan **todas** las componentes del mismo punto intermedio. No se puede avanzar $S$ completo y luego usar ese $S$ nuevo para $I$.
- Funciona igual con 3, 10 o 1000 ecuaciones; y cualquier método (Euler, RK2) se extiende igual.

## 7. El código mínimo

`f` devuelve las dos pendientes. `mas` suma listas componente por componente. `rk4_sistema` es RK4 escrito con listas (paso 1), y el bucle da un paso por día (paso 2), imprimiendo algunos días.

## 8. Pruébalo

Pulsa **Ejecutar**. Simula una **cuarentena**: baja `BETA` a `0.3`. ¿Llega el pico más tarde? ¿Es más bajo? ¿Cuántos se libran al final? Después prueba `BETA = 0.15`: como $0.15 < 0.2$, cada enfermo contagia a menos de una persona antes de recuperarse. ¿Qué pasa con la epidemia?

## 9. ¿Cuándo falla?

- **Avanzar las ecuaciones por separado** (primero toda la $S$, después la $I$ con la $S$ nueva) cambia el método y su precisión: hay que usar el mismo punto intermedio para todas.
- **Escalas muy distintas**: si una cantidad cambia en segundos y otra en años (sistemas rígidos), los métodos explícitos necesitan pasos diminutos.
- **El modelo no es la realidad**: el SIR supone que todos se cruzan con todos por igual y que nadie se vuelve a enfermar. Un método numérico perfecto no arregla un modelo demasiado simple.
- **Cantidades que no pueden ser negativas** (personas, concentraciones) pueden salir levemente negativas con pasos grandes. Es una señal de que el paso es demasiado grande.

## 10. En el software real

- **Salud pública**: en la pandemia de COVID-19 se usaron modelos SIR y versiones más detalladas para prever el pico de contagios y la ocupación de camas de hospital.
- **SciPy**: `solve_ivp` acepta sistemas directamente: la función devuelve una lista de pendientes y el valor inicial es una lista. Lo mismo vale para reacciones químicas, poblaciones de depredadores y presas, o circuitos eléctricos.

## 11. Compáralo

| | Una EDO | Sistema de EDO |
|---|---|---|
| Incógnita | Un número $y(t)$ | Una lista $\mathbf{u}(t) = [S, I, \dots]$ |
| Pendiente $f$ | Un número | Una lista |
| Valor inicial | Un número | Uno por componente |
| Método | Euler, RK2, RK4 | Los mismos, con listas |
| Ejemplos | Enfriamiento, carga de un capacitor | Epidemias, depredador-presa, [resortes](../edo-segundo-orden/) |

## 12. Practica y resume

**Resumen:** un sistema de EDO describe varias cantidades que cambian y se influyen entre sí. Se resuelve con los mismos métodos, tratando la incógnita como una lista: cada pendiente es una lista y todas las componentes avanzan juntas. Así se simulan epidemias, ecosistemas y circuitos.

**Autoevaluación**
1. Haz un paso de Euler (no RK4) del modelo SIR desde $[990, 10]$ con $h = 1$.
2. ¿Por qué no hace falta una tercera ecuación para los recuperados?
3. ¿Qué número del modelo cambiarías para representar que la gente se recupera más rápido?
