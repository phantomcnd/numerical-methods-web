---
title: Python mínimo
description: Lo justo de Python para leer y modificar todos los programas del curso, variables, listas, for, if, while y funciones.
unidad: u00-nivelacion
orden: 1
borrador: false
idea: Un programa es una receta, guarda datos en variables, repite pasos con for y while, decide con if y empaqueta recetas en funciones.
formula: \text{promedio} = \frac{x_1 + x_2 + \cdots + x_n}{n}
codigo: u00_python_minimo.py
aplicaciones:
  - cuadernos-jupyter
  - fisica-por-fotograma
referencias:
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: Kp4Mvapo5kc
    titulo: "Curso COMPLETO de PYTHON desde CERO para PRINCIPIANTES"
    canal: "MoureDev by Brais Moure"
---

## 1. El problema

Tienes las notas de seis compañeros: 14, 9, 17, 11, 8 y 16. Quieres el promedio y saber cuántos aprobaron (nota 11 o más). Con seis números lo haces a mano, pero ¿y con seis mil? ¿Y si cada semana llegan notas nuevas?

Todos los métodos de este curso repiten un cálculo muchas veces. Para eso usamos **Python**: un lenguaje que se lee casi como español (en inglés) y que puedes ejecutar aquí mismo, en el navegador.

## 2. La idea en una frase

Un programa es una receta: guarda datos en **variables**, repite pasos con **for** y **while**, decide con **if** y empaqueta recetas en **funciones**.

## 3. Analogía

Piensa en una receta de cocina:

- **Variables**: los recipientes con etiqueta ("azúcar = 200 g").
- **Lista**: una bandeja con varios ingredientes en orden.
- **for**: "a cada huevo de la bandeja, rómpelo y bátelo".
- **while**: "bate mientras la mezcla siga líquida".
- **if**: "si está muy espesa, agrega leche".
- **Función**: una receta con nombre que puedes usar dentro de otra ("prepara la masa").

## 4. Míralo

Mueve el control **Paso** para ver el `for` de la función `promedio` vuelta por vuelta. En cada vuelta, `x` toma el siguiente número de la lista y la variable `suma` crece. Al terminar la lista, la función divide 75 entre 6.

## 5. A mano

**Paso 1. Variables.** `suma = 0` crea un recipiente llamado `suma` con el valor 0. El signo `=` en Python significa **guardar**, no "es igual".

**Paso 2. El `for` recorre la lista.** `for x in numeros:` repite el bloque con sangría una vez por cada número:

| Vuelta | `x` | `suma = suma + x` |
|---|---|---|
| 1 | 14 | 0 + 14 = 14 |
| 2 | 9 | 14 + 9 = 23 |
| 3 | 17 | 23 + 17 = 40 |
| 4 | 11 | 40 + 11 = 51 |
| 5 | 8 | 51 + 8 = 59 |
| 6 | 16 | 59 + 16 = 75 |

**Paso 3. La función devuelve el resultado.** `return suma / len(numeros)`: `len` cuenta los elementos (6), así que devuelve $75 / 6 = 12.5$.

**Paso 4. `if` decide.** Para cada nota, `if nota >= 11:` suma 1 a `aprobados` solo si la condición es verdadera: 14, 17, 11 y 16 → **4 aprobados**.

**Paso 5. `while` repite mientras se cumpla algo.** Un capital de 1000 crece 10 % por año: 1100, 1210, 1331, … En el año 8 llega a 2143.59 y la condición `capital < 2000` deja de cumplirse: el bucle se detiene.

## 6. La fórmula

$$
\text{promedio} = \frac{x_1 + x_2 + \cdots + x_n}{n}
$$

En Python, cada pieza tiene su traducción:

| Matemática | Python |
|---|---|
| $x_1, x_2, \dots, x_n$ | `numeros = [14, 9, 17, ...]` |
| $x_1 + \cdots + x_n$ | un `for` que acumula en `suma` |
| $n$ | `len(numeros)` |
| "si la nota es al menos 11" | `if nota >= 11:` |
| "repetir hasta duplicar" | `while capital < 2000:` |

**La sangría importa:** las líneas que pertenecen a un `for`, `if`, `while` o `def` van corridas 4 espacios a la derecha. Así sabe Python dónde empieza y termina cada bloque.

## 7. El código mínimo

`promedio` es la función de las secciones 4 y 5: *paso 1* inicia la suma, *paso 2* es el `for` y *paso 3* devuelve el resultado. Después vienen el `if` (*paso 4*) que cuenta aprobados y el `while` que calcula cuántos años tarda en duplicarse un capital.

## 8. Pruébalo

Ejecuta el código. Después:

1. Agrega una nota a la lista, por ejemplo `20`. ¿Cambian el promedio y los aprobados?
2. Cambia `nota >= 11` por `nota > 11`. ¿Por qué baja la cuenta?
3. Cambia el `1.10` por `1.05` (5 % por año). ¿Cuántos años tarda ahora?

## 9. ¿Cuándo falla?

- **Olvidar la sangría** o mezclar espacios con tabulaciones: Python muestra `IndentationError`.
- **Confundir `=` con `==`**: `=` guarda un valor; `==` pregunta si dos valores son iguales (se usa en `if`).
- **Un `while` que nunca termina**: si la condición siempre es verdadera (por ejemplo, si el capital no crece), el programa se queda dando vueltas. En el editor, el botón **Detener** lo corta.
- **Dividir entre una lista vacía**: `len([])` es 0 y `suma / 0` da `ZeroDivisionError`.
- **Las listas empiezan en 0**: `notas[0]` es 14, el **primer** elemento; `notas[1]` es el segundo.

## 10. En el software real

- **Cuadernos Jupyter:** científicos, ingenieros y analistas de datos escriben Python en cuadernos donde mezclan código, gráficas y texto; casi todo el ecosistema de ciencia de datos (NumPy, SciPy, pandas) está en Python.
- **Videojuegos:** el bucle principal de un juego es un `while` que se repite 60 veces por segundo: lee los controles, actualiza la física con un `for` sobre todos los objetos y dibuja.

## 11. Compáralo

| | `for` | `while` |
|---|---|---|
| Cuándo usarlo | Sabes cuántas vueltas o tienes una lista | Repites hasta que pase algo |
| Ejemplo del curso | Sumar términos de una tabla | Bisección hasta llegar a la tolerancia |
| Riesgo | Casi ninguno | Que nunca termine |

## 12. Practica y resume

**Resumen:** variables para guardar, listas para varios datos, `for` para recorrer, `while` para repetir hasta que algo pase, `if` para decidir y `def` para crear funciones. Con eso puedes leer todos los programas del curso.

**Autoevaluación**
1. ¿Qué valor tiene `suma` después de la vuelta 3 del `for`?
2. Escribe una función `maximo(numeros)` que devuelva el número más grande de una lista usando un `for` y un `if`.
3. ¿Qué pasaría si en el `while` escribieras `capital = capital * 1` en lugar de `* 1.10`?
