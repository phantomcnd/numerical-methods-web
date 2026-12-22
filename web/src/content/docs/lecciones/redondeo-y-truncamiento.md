---
title: Error de redondeo y error de truncamiento
description: Los dos tipos de error de un método numérico, y por qué hacer el paso más pequeño no siempre mejora el resultado.
unidad: u01-error-taylor
orden: 3
borrador: false
idea: El truncamiento viene de cortar una fórmula matemática y baja al achicar el paso; el redondeo viene de las cifras limitadas de la computadora y crece al achicar el paso. El mejor paso equilibra los dos.
formula: E_{\text{total}}(h) \approx \underbrace{C\,h}_{\text{truncamiento}} + \underbrace{\frac{\varepsilon}{h}}_{\text{redondeo}}
codigo: u01_tipos_de_error.py
aplicaciones:
  - verificar-gradientes
  - dinero-y-decimales
referencias:
  - burden-analisis-numerico
  - chapra-metodos-numericos-para-ingenieros
videos:
  - id: N9uz37-zdak
    titulo: "Curso de Métodos Numéricos - Truncamiento y Redondeo"
    canal: "Andrés Mauricio Barragán Sarmiento"
---

## 1. El problema

La derivada de $f(x) = x^3$ en $x = 1$ vale exactamente 3. Una computadora puede aproximarla con la pendiente entre dos puntos muy cercanos:

$$
f'(1) \approx \frac{f(1 + h) - f(1)}{h}
$$

En la clase de cálculo aprendimos que, cuanto más pequeño es $h$, mejor es la aproximación. Probemos con $h = 0.1$, $0.01$, $0.001$… hasta $10^{-16}$. ¿El error baja siempre?

## 2. La idea en una frase

El **truncamiento** viene de cortar una fórmula matemática y baja al achicar el paso; el **redondeo** viene de las cifras limitadas de la computadora y crece al achicar el paso. El mejor paso equilibra los dos.

## 3. Analogía

Quieres medir la pendiente de una calle con una regla y un nivel.

- Si pones los dos puntos **muy separados**, la calle se curva entre ellos y la pendiente medida no es la del lugar exacto: eso es el **truncamiento**.
- Si los pones **pegados**, la diferencia de alturas es tan pequeña que el grosor de la raya de la regla (1 mm) se vuelve enorme comparado con ella: eso es el **redondeo**.

Hay una separación intermedia que da la mejor medida.

## 4. Míralo

Mueve el control **Paso**. El eje horizontal es $k$, con $h = 10^{-k}$. El eje vertical cuenta los **ceros del error** ($\log_{10}$ del error): $-3$ significa un error de 0.001; $-8$, de 0.00000001. Al principio, los puntos bajan siguiendo la línea punteada (solo truncamiento): cada vez que $h$ se divide entre 10, el error también. Cerca de $h = 10^{-8}$ se llega al mínimo. Después el error **sube** de forma irregular: domina el redondeo. Con $h = 10^{-16}$, la computadora cree que $1 + h = 1$ y la derivada sale 0.

## 5. A mano

**Paso 1. Con $h = 0.1$:**

1. $f(1.1) = 1.1^3 = 1.331$ y $f(1) = 1$.
2. Pendiente: $\dfrac{1.331 - 1}{0.1} = 3.31$.
3. Error: $|3.31 - 3| = 0.31$.

**Paso 2. Con $h = 0.01$:**

1. $f(1.01) = 1.030301$.
2. Pendiente: $\dfrac{1.030301 - 1}{0.01} = 3.0301$.
3. Error: $0.0301$. Dividimos $h$ entre 10 y el error también se dividió (casi) entre 10.

**¿De dónde sale ese error?** Desarrollando, $(1 + h)^3 = 1 + 3h + 3h^2 + h^3$, así que

$$
\frac{(1 + h)^3 - 1}{h} = 3 + 3h + h^2
$$

El error de truncamiento es $3h + h^2$: con $h = 0.1$ da $0.3 + 0.01 = 0.31$. ✓

**Paso 3. Con $h = 10^{-15}$**, la computadora calcula $(1 + 10^{-15}) - 1$ y obtiene $1.11 \times 10^{-15}$ en vez de $10^{-15}$: un error del **11 %** en una simple resta. Las primeras 15 cifras de $1.000000000000001$ y de $1$ son iguales; al restarlas solo quedan las cifras "de basura" del final. Eso se llama **cancelación**.

| $h$ | Error | ¿Qué domina? |
|---|---|---|
| $10^{-1}$ | 0.31 | Truncamiento |
| $10^{-4}$ | 0.0003 | Truncamiento |
| $10^{-8}$ | 0.000000004 | Equilibrio (el mejor) |
| $10^{-12}$ | 0.00027 | Redondeo |
| $10^{-15}$ | 0.33 | Redondeo |

## 6. La fórmula

$$
E_{\text{total}}(h) \approx \underbrace{C\,h}_{\text{truncamiento}} + \underbrace{\frac{\varepsilon}{h}}_{\text{redondeo}}
$$

- $C\,h$: el **error de truncamiento**. Aparece porque la fórmula de la pendiente es una versión "recortada" de la derivada (más adelante, con el [polinomio de Taylor](../polinomio-de-taylor/), veremos qué se recorta). Aquí $C = 3$.
- $\varepsilon / h$: el **error de redondeo**. $f(1 + h)$ y $f(1)$ tienen un error de tamaño $\varepsilon \approx 2.2 \times 10^{-16}$ ([épsilon de máquina](../punto-flotante/)), y al dividir entre un $h$ diminuto ese error se agranda.

El error total es mínimo cuando los dos términos son parecidos: $h \approx \sqrt{\varepsilon / C} \approx 10^{-8}$, justo lo que se ve en el gráfico.

## 7. El código mínimo

`derivada_adelante` es la fórmula de la pendiente (*paso 1*). El bucle prueba $h = 10^{-1}, \dots, 10^{-16}$ (*paso 2*); se escribe `1 / 10**k` porque `10**k` es un entero exacto y así el $h$ guardado es el más cercano posible. La línea *paso 3* compara con el valor exacto, 3. `f` usa `x * x * x` en lugar de `x**3` para que cada operación sea una multiplicación simple, igual en cualquier computadora.

## 8. Pruébalo

Ejecuta el código y busca el $h$ con el menor error. Después cambia la derivada por la **diferencia central**, `(f(x + h) - f(x - h)) / (2 * h)`, que tiene truncamiento $C\,h^2$. ¿Dónde está ahora el mejor $h$? ¿Es menor el error mínimo?

## 9. ¿Cuándo falla?

- **Achicar el paso "por si acaso".** Un $h$ demasiado pequeño empeora el resultado. Para derivadas hacia adelante, $h \approx 10^{-8}$ es una buena elección; para la diferencia central, $h$ entre $10^{-5}$ y $10^{-6}$.
- **Restar números casi iguales.** Cualquier fórmula que reste dos valores muy parecidos pierde cifras. A veces se puede reescribir: por ejemplo, $\sqrt{x + 1} - \sqrt{x}$ es lo mismo que $\dfrac{1}{\sqrt{x + 1} + \sqrt{x}}$, que no resta nada.
- **Creer que el redondeo es despreciable.** Un error de $10^{-16}$ parece nada, pero se amplifica al dividir entre números pequeños o al repetir millones de operaciones.

## 10. En el software real

- **Verificar gradientes en redes neuronales:** para revisar que las derivadas de una red estén bien programadas, se comparan con diferencias finitas. Las librerías usan $h$ alrededor de $10^{-5}$ a $10^{-7}$ precisamente por el equilibrio de esta lección.
- **Dinero y decimales:** los sistemas contables evitan el redondeo binario usando centavos enteros o decimales exactos; así una suma de millones de pagos no "pierde" centavos.
- **SciPy:** `scipy.optimize.approx_fprime` calcula derivadas numéricas y elige por defecto un paso cercano a $\sqrt{\varepsilon} \approx 1.5 \times 10^{-8}$.

## 11. Compáralo

| | Truncamiento | Redondeo |
|---|---|---|
| Origen | El método: cortar una fórmula infinita | La computadora: cifras limitadas |
| Si achicas $h$ | Baja | Sube |
| ¿Existe con aritmética exacta? | Sí | No |
| Cómo reducirlo | Métodos de mayor orden | Evitar restas de números parecidos, usar más bits |

## 12. Practica y resume

**Resumen:** todo cálculo numérico tiene dos errores. El truncamiento depende del método y baja con el paso; el redondeo depende de la computadora y crece cuando el paso es muy pequeño. El mejor paso está donde los dos se equilibran, cerca de $h = 10^{-8}$ para una derivada hacia adelante.

**Autoevaluación**
1. Calcula a mano la pendiente con $h = 0.001$ para $f(x) = x^3$ en $x = 1$. ¿Cuánto vale el error?
2. ¿Por qué con $h = 10^{-16}$ la derivada sale exactamente 0?
3. Si un método tiene truncamiento $C\,h^2$ y redondeo $\varepsilon / h$, ¿el mejor $h$ será mayor o menor que $10^{-8}$?
