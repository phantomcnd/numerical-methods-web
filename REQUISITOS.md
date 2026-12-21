# Definición del proyecto: Métodos Numéricos desde cero

> Objetivo: que una persona **sin conocimientos previos** pueda decir *"ah, así funciona, ahora entiendo"*.
> No basta con mostrar la información: cada concepto se **construye**, se **ve**, se **toca**, se **programa** y se **conecta**
> con la ingeniería de software real.
>
> Complementa a [PLAN.md](PLAN.md), que cubre la tecnología y la arquitectura.

---

## 1. Para quién es (perfiles)

| Perfil | Qué sabe | Qué necesita |
|---|---|---|
| **A. Desde cero** | Aritmética, poco álgebra, nada de Python | Nivelación, analogías y cero fórmulas sin explicar |
| **B. Estudiante del curso** | Cálculo básico, algo de Python | Entender el porqué, practicar para el examen, código que pueda reproducir de memoria |
| **C. Programador** | Python o otro lenguaje, poca matemática | Ver dónde se usa esto en el software real |

Cada lección debe servir a los tres: **capas que se abren a demanda**, nunca un muro de texto.

---

## 2. Principios pedagógicos (con respaldo en investigación)

1. **Primero la intuición, después la fórmula.** Orden concreto → visual → abstracto. Primero el problema y el dibujo, al final el símbolo.
2. **Ejemplos resueltos con desvanecimiento** (*worked examples + fading*). Para un novato, ver un ejemplo resuelto completo enseña más que resolverlo solo, porque reduce la carga cognitiva. Después se van quitando pasos: primero se omite el último, luego los dos últimos, y así hasta resolverlo solo. Para principiantes funciona mejor quitar los pasos desde el final (*backward fading*).
3. **Autoexplicación.** Preguntas cortas en medio de la lección: *"¿por qué elegimos el subintervalo izquierdo?"*, con respuesta desplegable.
4. **Predecir antes de revelar.** *"¿Qué crees que pasará si la tolerancia es 10 veces menor?"* → el estudiante predice y luego lo comprueba en el gráfico.
5. **Una idea por bloque.** Nada de párrafos largos: frases cortas, un concepto y su visual.
6. **Cuidado con la inversión por experticia.** Al que ya sabe, el ejemplo resuelto le estorba. Por eso las capas se pueden saltar (*"ya sé esto → ir al código"*).
7. **Repetición espaciada.** Cada unidad empieza con 3 preguntas de repaso de la anterior.
8. **Errores comunes explícitos.** Sección *"Aquí se equivoca casi todo el mundo"* en cada método.

---

## 3. Anatomía de una lección (plantilla obligatoria)

Cada método sigue **las mismas 12 secciones en el mismo orden**. Así el estudiante sabe dónde buscar cada cosa.

| # | Sección | Contenido | Ejemplo (Bisección) |
|---|---|---|---|
| 1 | **El problema** | Situación real, sin matemáticas | "Tu programa funcionaba ayer y hoy no; hay 1000 commits en medio. ¿Cómo encuentras el culpable en 10 pasos?" |
| 2 | **La idea en una frase** | La intuición en lenguaje cotidiano | "Parte el camino a la mitad y quédate con la mitad donde está el problema." |
| 3 | **Analogía** | Algo que ya conoces | Adivinar un número del 1 al 100 con "más alto / más bajo" |
| 4 | **Míralo** | Gráfico interactivo paso a paso con deslizador | Intervalo [a,b] que se encoge, con f(a), f(c) y f(b) coloreados por signo |
| 5 | **A mano** | Ejemplo resuelto completo, cada paso numerado | Iteraciones 1, 2 y 3 con tabla |
| 6 | **La fórmula** | Cada símbolo explicado en palabras, con colores | `c = (a+b)/2` → "c es el punto medio" |
| 7 | **El código mínimo** | ≤ 15 líneas; cada línea con el número del paso de la sección 5 | Ver §5 |
| 8 | **Pruébalo** | Editor ejecutable con valores para cambiar | Cambiar f(x), a, b y la tolerancia |
| 9 | **¿Cuándo falla?** | Límites, casos borde y errores comunes | Sin cambio de signo, raíces dobles |
| 10 | **En el software real** | Dónde se usa en ingeniería de software | `git bisect`, búsqueda binaria, depuración |
| 11 | **Compáralo** | Contra otros métodos de la unidad: velocidad, robustez | Bisección vs Newton vs Secante (iteraciones) |
| 12 | **Practica + resumen** | Ejercicios graduados con desvanecimiento, tarjeta resumen y 3 preguntas de autoevaluación | Ficha imprimible de 1 página |

Al final de cada lección: **"Viene de" / "Te lleva a"**, con enlaces a los prerrequisitos y a lo que sigue (ver §6).

---

## 4. Ruta de aprendizaje: lo que agregamos al original

### Unidad 0 – Nivelación (NUEVA, no existe en ESPOL)
Para el perfil A. Cada tema en 5–10 minutos, solo lo necesario:
- 0.1 Python mínimo: variables, `if`, `while`, `for`, funciones, listas
- 0.2 NumPy mínimo: arreglos, operaciones vectoriales; matplotlib: una gráfica
- 0.3 Funciones y gráficas: qué es f(x), qué es una raíz
- 0.4 Derivada intuitiva: pendiente, "qué tan rápido cambia"
- 0.5 Integral intuitiva: área bajo la curva
- 0.6 Matrices intuitivas: tabla de números, sistema de ecuaciones
- 0.7 Cómo leer la notación matemática: Σ, Δ, |x|, subíndices

### Unidades 1–8 (temario del curso, rehechas con la plantilla §3)
1. Error y Taylor · 2. Raíces · 3. Sistemas de ecuaciones · 4. Interpolación · 5. Integración y derivación · 6. EDO · 7. EDP · 8. Regresión

### Unidad 9 – Proyecto integrador (NUEVA)
Un mismo problema de software resuelto con varias unidades. Ejemplo: **un mini motor de física para un juego** que usa interpolación para la animación, EDO con Euler o RK4 para el movimiento, raíces para detectar colisiones y regresión para medir el rendimiento.

### Extras transversales (NUEVO)
- **Glosario** con definiciones que aparecen al pasar el mouse sobre cada término
- **Mapa de conceptos interactivo** (grafo de §6)
- **Comparador de métodos**: misma función, varios métodos, carrera de convergencia
- **Hoja resumen por unidad** (PDF de 1 página para estudiar)
- **Banco de ejercicios** por tema, dificultad y tipo de examen

---

## 5. Normas del código: simple, reproducible, memorizable

### Reglas
1. **Un mismo esqueleto para todos los métodos iterativos**, para que se aprenda una vez y sirva para todos:
   ```
   1. datos de entrada
   2. repetir mientras error > tolerancia:
        a. calcular nuevo valor
        b. medir error
        c. actualizar
   3. devolver resultado
   ```
2. **Nombres en español y descriptivos**: `tramo`, `tolerancia`, `raiz`; nada de `x_k1`.
3. **Prohibido en el código mínimo**: comprensiones de listas anidadas, `lambda` dentro de `lambda`, operadores ternarios encadenados, *slicing* avanzado y funciones de más de 15 líneas.
4. **Cada línea con el número del paso de la explicación a mano**, para relacionar directamente teoría y código.
5. **Tres versiones de cada algoritmo**:
   - **Mínima** (≤ 15 líneas): la que se memoriza.
   - **Con tabla** (imprime las iteraciones): la del examen.
   - **Robusta** (validaciones, máximo de iteraciones): la de la librería.
6. **Todo el código se prueba automáticamente** (pytest en CI). Ningún ejemplo publicado puede fallar.

### Ejemplo: Bisección mínima
```python
def biseccion(f, a, b, tolerancia):
    tramo = b - a                       # paso 0: tamaño del intervalo
    while tramo > tolerancia:           # paso 4: ¿ya es suficientemente pequeño?
        c = (a + b) / 2                 # paso 1: punto medio
        if f(a) * f(c) < 0:             # paso 2: ¿el cambio de signo está a la izquierda?
            b = c                       # paso 3a: quedarse con [a, c]
        else:
            a = c                       # paso 3b: quedarse con [c, b]
        tramo = b - a
    return (a + b) / 2
```
Newton, Secante, Punto Fijo, Jacobi y Gauss-Seidel usan **el mismo esqueleto**: solo cambia la línea "calcular nuevo valor".

---

## 6. Todo conectado: mapa de dependencias

```
Unidad 0 (nivelación)
   │
   ▼
Error / punto flotante ──────────────────────────────┐ (todo método tiene error)
   │                                                  │
Taylor ─┬─► Newton-Raphson (Taylor de 1er orden)      │
        ├─► Derivación numérica (Taylor truncado)     │
        └─► EDO: Euler y Taylor 3 términos ──► Runge-Kutta ──► EDP (malla de EDOs)
                                                              ▲
Bisección ─► Falsa posición ─► Secante ─► Newton              │
                                                              │
Sistemas lineales (Gauss, LU, Jacobi, Gauss-Seidel) ──────────┤ (EDP implícitas = sistema lineal)
   ├─► Interpolación Vandermonde (es un sistema)              │
   ├─► Trazadores cúbicos (sistema tridiagonal)               │
   └─► Regresión (ecuaciones normales = sistema)              │
                                                              │
Interpolación ─┬─► Integración Newton-Cotes (integrar el polinomio interpolante: trapecio, Simpson)
               └─► Derivación por diferencias divididas
```
Cada lección muestra su nodo en este mapa: **"estás aquí"**.

---

## 7. Aplicaciones en ingeniería de software (sección 10 de cada lección)

| Unidad | Método | Dónde aparece en software real |
|---|---|---|
| 1 | Punto flotante / error | `0.1 + 0.2 != 0.3`; por qué el dinero se guarda en centavos o `Decimal`; comparar con tolerancia en tests (`pytest.approx`) |
| 1 | Taylor | Cómo calcula `math.sin` una computadora; aproximaciones rápidas en gráficos y juegos |
| 2 | Bisección | `git bisect`, búsqueda binaria, *binary search* en bases de datos ordenadas |
| 2 | Newton-Raphson | Raíz cuadrada en hardware y librerías; optimizadores en *machine learning* |
| 2 | Raíces en general | Detección de colisiones en juegos (cuándo se cruzan dos trayectorias); *ray tracing* |
| 3 | Sistemas lineales | Gráficos 3D (matrices de transformación); circuitos; balanceo de cargas |
| 3 | Métodos iterativos | **PageRank** de Google (iteración sobre la matriz de enlaces); sistemas de recomendación |
| 4 | Interpolación / splines | Animaciones CSS y *easing*; fuentes tipográficas (curvas Bézier); redimensionar imágenes; *keyframes* en videojuegos |
| 5 | Integración numérica | Motores de física; métricas acumuladas (consumo, área bajo una curva de uso); probabilidades |
| 5 | Derivación numérica | Detección de bordes en imágenes; gradientes en ML cuando no hay derivada exacta |
| 6 | EDO (Euler, RK4) | Motores de física de juegos (posición y velocidad); simulaciones de epidemias; órbitas y drones |
| 7 | EDP | Desenfoque de imágenes (la ecuación del calor = *blur*); simulación de fluidos y humo en juegos; mapas de calor |
| 8 | Regresión | *Machine learning* básico; predecir la carga de un servidor; tendencias en dashboards |

---

## 8. Funcionalidades del sitio (prioridades)

**Imprescindible (MVP)**
- Plantilla de lección de §3 con pestañas o capas desplegables
- Gráfico interactivo paso a paso (deslizador por iteración)
- Editor de Python ejecutable en el navegador (Pyodide)
- Fórmulas con KaTeX y símbolos coloreados según su significado
- Buscador, modo oscuro y diseño para celular
- Unidad 0 de nivelación

**Importante**
- Glosario emergente, mapa de conceptos y "viene de / te lleva a"
- Ejercicios autocorregidos (el estudiante escribe la respuesta y se verifica)
- Progreso guardado en el navegador (`localStorage`, sin cuentas)
- Comparador de métodos

**Deseable**
- Modo "explícamelo más simple" vs "modo examen"
- Hojas resumen en PDF
- Proyecto integrador (Unidad 9)

---

## 9. Criterio de calidad: la "prueba del novato"

Una lección **no se publica** hasta cumplir todo esto:
- [ ] Una persona del perfil A explica la idea con sus palabras después de leerla
- [ ] No hay ningún símbolo sin explicar en palabras
- [ ] Tiene analogía, gráfico interactivo, ejemplo a mano y código mínimo
- [ ] El código mínimo tiene ≤ 15 líneas y cada línea se relaciona con un paso
- [ ] Todo el código pasa los tests automáticos
- [ ] Incluye al menos una aplicación real en software
- [ ] Tiene enlaces de "viene de" y "te lleva a"
- [ ] Se ve bien en un celular

---

## 10. Decisiones abiertas

1. ¿Nombres de variables en español (como el curso ESPOL) o en inglés (estándar en la industria)? → Propuesta: **español en las lecciones** y una nota con el equivalente en inglés.
2. ¿Videos propios o solo animaciones interactivas? → Propuesta: interactivo primero, video opcional.
3. ¿Ejercicios con soluciones visibles o desbloqueables después de intentar? → Propuesta: botón "intentar primero" que revela pistas y luego la solución.
4. Contenido original de ESPOL: usarlo como **guía del temario**. Los textos, ejercicios y gráficos se redactan desde cero (o se pide permiso).

---

### Fuentes consultadas
- Efecto del ejemplo resuelto y carga cognitiva: https://en.wikipedia.org/wiki/Worked-example_effect
- Desvanecimiento hacia atrás para novatos (guía EEF): https://www.lancashire.gov.uk/media/963520/eef-worked-examples-fame.pdf
- Fading y memoria de trabajo: https://escholarship.org/uc/item/2854h4v0
- Referentes de libros interactivos: TU Delft (https://oit.tudelft.nl/Computational-Science-Interactive-Textbook/main/introduction.html), Manchester (https://cfdemons.github.io/numericPythonBook/_md/index.html), LeMesurier (https://lemesurierb.people.charleston.edu/numerical-methods-and-analysis-python/)
