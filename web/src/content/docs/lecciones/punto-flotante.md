---
title: Números en punto flotante
description: Por qué una computadora no puede guardar 0.1 exactamente, y qué consecuencias tiene al hacer cuentas.
unidad: u01-error-taylor
orden: 2
borrador: false
idea: La computadora guarda los números en binario con una cantidad fija de cifras; muchos decimales sencillos, como 0.1, tienen infinitas cifras en binario y se guardan recortados.
formula: x = \pm\, 1.b_1 b_2 \ldots b_{52} \times 2^{e}, \qquad \varepsilon = 2^{-52} \approx 2.2 \times 10^{-16}
codigo: u01_punto_flotante.py
aplicaciones:
  - dinero-y-decimales
  - misil-patriot
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: jaOH5tBESUo
    titulo: "Explicación de números en punto flotante IEEE 754 (32 bits)"
    canal: "Bencho"
---

## 1. El problema

Abre Python y escribe `0.1 + 0.2`. La respuesta es:

```
0.30000000000000004
```

Y `0.1 + 0.2 == 0.3` da `False`. No es un error de Python: pasa en JavaScript, en Excel, en C y en tu calculadora científica (aunque algunas lo disimulan). ¿Por qué una computadora, que hace miles de millones de cuentas por segundo, no puede sumar 0.1 y 0.2?

## 2. La idea en una frase

La computadora guarda los números en binario con una cantidad fija de cifras; muchos decimales sencillos, como 0.1, tienen infinitas cifras en binario y se guardan recortados.

## 3. Analogía

Escribe $1/3$ en decimal con 4 cifras: $0.3333$. Ahora suma tres veces: $0.3333 + 0.3333 + 0.3333 = 0.9999$, no 1. Nadie se equivocó: es que $1/3$ no cabe en un número finito de cifras decimales.

A la computadora le pasa lo mismo, pero en binario: $1/10$ en binario es como $1/3$ en decimal. Tiene infinitas cifras y hay que cortarlo.

## 4. Míralo

Mueve el control **Paso**. Convertimos 0.1 a binario multiplicando por 2 una y otra vez. Cada bit 1 suma una fracción ($1/16$, $1/32$, $1/256$…) y la curva sube hacia la línea punteada (0.1), pero **nunca la toca**. Fíjate en el paso 5: vuelve a aparecer 0.2, el mismo número del paso 1, así que el patrón **0011** se repetirá para siempre.

## 5. A mano

**Pasar 0.1 a binario.** El truco: multiplicar por 2; la parte entera es el siguiente bit; seguir con lo que queda después del punto.

| Paso | Cálculo | Bit | Queda |
|---|---|---|---|
| 1 | $0.1 \times 2 = 0.2$ | 0 | 0.2 |
| 2 | $0.2 \times 2 = 0.4$ | 0 | 0.4 |
| 3 | $0.4 \times 2 = 0.8$ | 0 | 0.8 |
| 4 | $0.8 \times 2 = 1.6$ | 1 | 0.6 |
| 5 | $0.6 \times 2 = 1.2$ | 1 | 0.2 ← ¡otra vez! |
| 6 | $0.2 \times 2 = 0.4$ | 0 | 0.4 |

Así que $0.1 = 0.0\overline{0011}_2 = 0.000110011001100\ldots_2$, sin fin.

**Lo que se guarda.** Un número de 64 bits (el `float` de Python) guarda 52 bits después del primer 1. Hay que cortar en algún lugar, y el valor guardado resulta:

$$
0.1000000000000000055511151231257827\ldots
$$

Muy cerca de 0.1, pero no igual. Lo mismo pasa con 0.2 y con 0.3, y al sumar, los pequeños errores no se cancelan: $0.1 + 0.2$ da el número guardable más cercano a $0.30000000000000004$, que **no** es el mismo que se usa para 0.3.

**Épsilon de máquina.** ¿Cuál es el número más pequeño que, sumado a 1, la computadora todavía nota? Probamos con 1, 1/2, 1/4… hasta que $1 + \varepsilon/2$ da exactamente 1. El resultado es $\varepsilon = 2^{-52} \approx 2.2 \times 10^{-16}$: un `float` tiene unas **15 a 16 cifras significativas**.

## 6. La fórmula

$$
x = \pm\, 1.b_1 b_2 \ldots b_{52} \times 2^{e}
$$

- $\pm$: 1 bit para el signo.
- $1.b_1 b_2 \ldots b_{52}$: la **mantisa**, con 52 bits después del punto (el 1 inicial no se guarda: siempre está).
- $e$: el **exponente**, con 11 bits; va aproximadamente de $-1022$ a $1023$.

Es como la notación científica ($6.02 \times 10^{23}$), pero en base 2. Se llama **punto flotante** porque el punto "flota" según el exponente: el mismo formato guarda números enormes y diminutos.

$$
\varepsilon = 2^{-52} \approx 2.2 \times 10^{-16}
$$

$\varepsilon$ es el **épsilon de máquina**: el error relativo de redondeo nunca pasa de $\varepsilon/2$ al guardar un número.

## 7. El código mínimo

`a_binario` es la tabla de la sección 5: *paso 1* multiplica por 2, *paso 2* toma la parte entera como bit y *paso 3* se queda con la parte fraccionaria. `epsilon_maquina` divide entre 2 mientras la computadora todavía distinga `1 + eps/2` de 1. Las últimas líneas muestran la forma correcta de comparar decimales: no con `==`, sino viendo si la diferencia es muy pequeña.

## 8. Pruébalo

Ejecuta el código. Después cambia `a_binario(0.1, 24)` por `a_binario(0.5, 24)` y luego por `a_binario(0.375, 24)`. ¿Por qué esos dos sí terminan en ceros? Pista: escribe 0.5 y 0.375 como fracciones.

## 9. ¿Cuándo falla?

- **Comparar con `==`.** Nunca compares decimales calculados con `==`. Usa una tolerancia: `abs(a - b) < 1e-9`, o `math.isclose(a, b)`.
- **Sumar muchos números pequeños.** Sumar 0.1 diez veces da `0.9999999999999999`. Con millones de sumas el error se acumula. Python tiene `math.fsum` para sumar con más cuidado.
- **Números muy grandes con muy pequeños.** $10^{16} + 1$ da $10^{16}$: el 1 se pierde porque no hay cifras suficientes para guardarlo.
- **Restar números casi iguales.** Es la **cancelación**, la fuente de error más peligrosa; la vemos en la [siguiente lección](../redondeo-y-truncamiento/).

## 10. En el software real

- **Dinero:** los bancos y las tiendas en línea no guardan los precios como `float`. Usan enteros (centavos) o tipos decimales exactos como `decimal.Decimal` de Python, porque 0.1 sol tiene que ser exactamente 0.1.
- **Misil Patriot (1991):** el reloj contaba décimas de segundo guardando 0.1 con 24 bits. El recorte (unos 0.000000095 por décima) acumuló 0.34 s en 100 horas: un error de más de 500 metros en la posición del blanco.
- **Videojuegos:** en mundos muy grandes, los objetos lejos del origen tiemblan porque sus coordenadas tienen menos cifras disponibles para los decimales; los motores mueven el origen junto con el jugador para evitarlo.

## 11. Compáralo

| Tipo | Bits | Cifras significativas | Épsilon |
|---|---|---|---|
| `float32` (precisión simple) | 32 | unas 7 | $2^{-23} \approx 1.2 \times 10^{-7}$ |
| `float` de Python (`float64`, doble) | 64 | unas 16 | $2^{-52} \approx 2.2 \times 10^{-16}$ |
| `decimal.Decimal` | Variable | Las que pidas | Exacto para decimales |
| Enteros de Python | Variable | Exactos | No aplica |

## 12. Practica y resume

**Resumen:** la computadora guarda los números en binario con 52 bits de mantisa. Los decimales como 0.1 tienen infinitas cifras binarias y se recortan, así que las cuentas con decimales casi nunca son exactas. El épsilon de máquina, $2.2 \times 10^{-16}$, mide ese recorte: un `float` tiene unas 16 cifras significativas.

**Autoevaluación**
1. Convierte 0.25 a binario con el método de la sección 5. ¿Termina?
2. ¿Por qué `0.1 + 0.2 == 0.3` da `False` pero `0.5 + 0.25 == 0.75` da `True`?
3. Si un cálculo da `2.9999999999999996` y la respuesta exacta es 3, ¿cuál es su error relativo? Compáralo con $\varepsilon$.
