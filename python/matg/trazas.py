"""Trazas: lo que el gráfico paso a paso del sitio dibuja en cada iteración.

Cada método produce un diccionario con un formato genérico; el componente web
solo lo dibuja. Así, agregar un método nuevo NO requiere escribir JavaScript.

Formato:
    titulo     texto que describe el gráfico
    ejes       {"x": [min, max], "y": [min, max]}
    curvas     [{"etiqueta": str, "x": [...], "y": [...], "estilo": "referencia"?}]
               (fijas en todos los pasos; "referencia" se dibuja punteada y tenue)
    columnas   encabezados de la tabla de iteraciones
    pasos      [{"fila": [...], "explicacion": str, "marcas": [...]}]

Marcas disponibles (por paso):
    {"tipo": "intervalo", "desde": x1, "hasta": x2}
    {"tipo": "linea_v", "x": x, "etiqueta": str}
    {"tipo": "punto", "x": x, "y": y, "etiqueta": str}
    {"tipo": "curva", "x": [...], "y": [...], "etiqueta": str}

También genera la SALIDA de cada ejemplo de python/examples: el sitio la muestra
ya calculada, así el estudiante ve el resultado sin descargar Python en el navegador.

Uso:  python -m matg.trazas          (escribe web/src/data/trazas y web/src/data/salidas)
"""

import contextlib
import io
import json
import math
import runpy
import sys
from pathlib import Path

from matg.edo import (
    heun,
    paso_euler,
    paso_heun,
    paso_rk4,
    rk4,
    rk4_sistema,
    segundo_orden_a_sistema,
    taylor2,
)
from matg.edp import (
    calor_explicito_tabla,
    calor_implicito_tabla,
    laplace_gauss_seidel,
    laplace_sistema,
    onda_explicita,
    placa_inicial,
)
from matg.errores import (
    errores_derivada,
    serie_exponencial,
    taylor_cos,
    valor_binario,
)
from matg.integracion import (
    GAUSS_LEGENDRE,
    cuadratura_gauss,
    diferencia_adelante,
    diferencia_atras,
    diferencia_central,
    integral_doble_trapecio,
    simpson_13,
    simpson_38,
    trapecio,
)
from matg.interpolacion import (
    base_lagrange,
    coeficientes_newton,
    curva_parametrica,
    evaluar_newton,
    evaluar_polinomio,
    evaluar_trazador,
    lagrange,
    punto_parametrico,
    trazador_cubico_natural,
    vandermonde,
)
from matg.nivelacion import (
    cambios_de_signo,
    diferencias,
    pendiente_secante,
    resolver_2x2,
    suma_rectangulos,
)
from matg.raices import (
    biseccion_tabla,
    falsa_posicion_tabla,
    newton_raphson_tabla,
    punto_fijo_tabla,
    secante_tabla,
)
from matg.regresion import (
    ajuste_exponencial,
    coeficiente_determinacion,
    evaluar_multiple,
    regresion_lineal,
    regresion_multiple,
    regresion_polinomial,
    suma_residuos,
)
from matg.sistemas import factorizar_lu, gauss_seidel, jacobi, numero_condicion, resolver_lu

DECIMALES = 6


def _r(valor):
    return round(valor, DECIMALES)


def _muestrear(f, desde, hasta, puntos=121):
    paso = (hasta - desde) / (puntos - 1)
    xs = [desde + i * paso for i in range(puntos)]
    return [_r(x) for x in xs], [_r(f(x)) for x in xs]


def _ejes(xs, ys, margen=0.08):
    alto = max(ys) - min(ys)
    return {"x": [xs[0], xs[-1]], "y": [_r(min(ys) - margen * alto), _r(max(ys) + margen * alto)]}


# --- Unidad 0: nivelación --------------------------------------------------------------


def traza_u00_python_minimo():
    notas = [14, 9, 17, 11, 8, 16]
    pasos, suma, puntos = [], 0, []
    for vuelta, nota in enumerate(notas, start=1):
        suma += nota
        puntos.append((vuelta, suma))
        pasos.append(
            {
                "fila": [vuelta, nota, suma],
                "explicacion": (
                    f"Vuelta {vuelta} del for: x vale {nota}, así que suma = "
                    f"{suma - nota} + {nota} = {suma}."
                ),
                "marcas": [
                    {"tipo": "curva", "x": [p for p, _ in puntos], "y": [v for _, v in puntos]},
                    *[_punto(p, v) for p, v in puntos[:-1]],
                    _punto(vuelta, suma, str(suma)),
                ],
            }
        )
    pasos.append(
        {
            "fila": ["fin", "—", suma],
            "explicacion": (
                f"Se acabó la lista. return suma / len(numeros) = {suma} / {len(notas)} = "
                f"{suma / len(notas)}."
            ),
            "marcas": [
                {"tipo": "curva", "x": [p for p, _ in puntos], "y": [v for _, v in puntos]},
                *[_punto(p, v) for p, v in puntos],
            ],
        }
    )
    return {
        "titulo": "Un for que suma: la variable suma crece en cada vuelta",
        "ejes": {"x": [0.5, 6.5], "y": [0, 85]},
        "curvas": [],
        "columnas": ["Vuelta", "x", "suma"],
        "pasos": pasos,
    }


def _parabola():
    xs, ys = _muestrear(lambda x: x * x, 0, 2)
    return {"etiqueta": "y = x²", "x": xs, "y": ys, "estilo": "referencia"}


def traza_u00_numpy_minimo():
    pasos = []
    for n in [3, 5, 9, 17, 33]:
        xs = [2 * i / (n - 1) for i in range(n)]
        ys = [x * x for x in xs]
        pasos.append(
            {
                "fila": [n, _r(2 / (n - 1))],
                "explicacion": (
                    f"np.linspace(0, 2, {n}) da {n} puntos separados {2 / (n - 1):g}. "
                    "y = x**2 los evalúa todos de una vez; al unirlos con rectas, con más puntos "
                    "la gráfica se parece más a la curva real."
                ),
                "marcas": [
                    {"tipo": "curva", "x": [_r(x) for x in xs], "y": [_r(y) for y in ys]},
                    *[_punto(x, y) for x, y in zip(xs, ys, strict=True)],
                ],
            }
        )
    return {
        "titulo": "np.linspace: más puntos, gráfica más suave",
        "ejes": {"x": [-0.1, 2.1], "y": [-0.25, 4.3]},
        "curvas": [_parabola()],
        "columnas": ["Puntos", "Separación"],
        "pasos": pasos,
    }


def traza_u00_funciones():
    def f(x):
        return x * x - 4

    xs = list(range(-3, 4))
    raices = {a for a, _ in cambios_de_signo(xs, [f(x) for x in xs])}
    pasos, vistos = [], []
    for x in xs:
        y = f(x)
        vistos.append((x, y))
        base = f"({x})" if x < 0 else str(x)
        if y == 0:
            texto = f"f({x}) = {base}² − 4 = 0: el punto está SOBRE el eje x. ¡x = {x} es una raíz!"
        else:
            lugar = "arriba" if y > 0 else "abajo"
            texto = f"f({x}) = {base}² − 4 = {y}: el punto queda {lugar} del eje x."
        pasos.append(
            {
                "fila": [x, y, "raíz" if x in raices else ("+" if y > 0 else "−")],
                "explicacion": texto,
                "marcas": [
                    *[_punto(a, b) for a, b in vistos[:-1]],
                    _punto(x, y, f"({x}, {y})"),
                ],
            }
        )
    xm, ym = _muestrear(f, -3.2, 3.2)
    return {
        "titulo": "f(x) = x² − 4: una tabla de valores se convierte en puntos",
        "ejes": {"x": [-3.5, 3.5], "y": [-5, 6.6]},
        "curvas": [{"etiqueta": "f(x) completa", "x": xm, "y": ym, "estilo": "referencia"}],
        "columnas": ["x", "f(x)", "Signo"],
        "pasos": pasos,
    }


def traza_u00_derivada():
    def f(x):
        return x * x

    pasos = []
    for h in [1, 0.5, 0.25, 0.1, 0.01]:
        m = pendiente_secante(f, 1, h)
        pasos.append(
            {
                "fila": [h, _r(1 + h), _r(m)],
                "explicacion": (
                    f"h = {h}: la recta une (1, 1) con ({1 + h:g}, {f(1 + h):g}). Sube "
                    f"{f(1 + h) - 1:g} al avanzar {h}: pendiente {m:g}. Cuanto más cerca el "
                    "segundo punto, más se acerca a 2."
                ),
                "marcas": [
                    {"tipo": "curva", "x": [0, 2.2], "y": [_r(1 - m), _r(1 + 1.2 * m)]},
                    _punto(1, 1),
                    _punto(1 + h, f(1 + h), "x + h" if h >= 0.25 else None),
                ],
            }
        )
    pasos.append(
        {
            "fila": ["→ 0", 1, 2],
            "explicacion": (
                "Cuando h se acerca a 0, la recta solo toca la curva en x = 1: es la tangente. "
                "Su pendiente, 2, es la derivada de x² en x = 1."
            ),
            "marcas": [
                {"tipo": "curva", "x": [0, 2.2], "y": [-1, 3.4]},
                _punto(1, 1, "pendiente 2"),
            ],
        }
    )
    xm, ym = _muestrear(f, -0.2, 2.2)
    return {
        "titulo": "Derivada: la pendiente de rectas cada vez más cortas",
        "ejes": {"x": [-0.2, 2.2], "y": [-2.3, 5]},
        "curvas": [{"etiqueta": "y = x²", "x": xm, "y": ym, "estilo": "referencia"}],
        "columnas": ["h", "x + h", "Pendiente"],
        "pasos": pasos,
    }


def _escalera(f, a, b, n):
    ancho = (b - a) / n
    xs, ys = [a], [0.0]
    for i in range(n):
        izq, der = a + i * ancho, a + (i + 1) * ancho
        alto = f(izq)
        xs += [izq, der, der]
        ys += [alto, alto, 0.0]
    return {"tipo": "curva", "x": [_r(x) for x in xs], "y": [_r(y) for y in ys]}


def traza_u00_integral():
    def f(x):
        return x * x

    pasos = []
    for n in [2, 4, 8, 16, 32]:
        area = suma_rectangulos(f, 0, 2, n)
        pasos.append(
            {
                "fila": [n, _r(2 / n), _r(area), _r(8 / 3 - area)],
                "explicacion": (
                    f"{n} rectángulos de ancho {2 / n:g}, con la altura de f en su borde "
                    f"izquierdo: área {area:.4f}. Falta {8 / 3 - area:.4f} para llegar a 8/3."
                ),
                "marcas": [_escalera(f, 0, 2, n)],
            }
        )
    return {
        "titulo": "Integral: el área bajo la curva, con rectángulos cada vez más finos",
        "ejes": {"x": [-0.1, 2.1], "y": [-0.25, 4.3]},
        "curvas": [_parabola()],
        "columnas": ["Rectángulos", "Ancho", "Área", "Lo que falta"],
        "pasos": pasos,
    }


def traza_u00_matrices():
    A, b = [[2, 1], [1, 2]], [25, 20]
    x, y = resolver_2x2(A, b)
    recta1 = {"tipo": "curva", "x": [0.5, 12.5], "y": [24, 0]}
    recta2 = {"tipo": "curva", "x": [0, 20], "y": [10, 0]}
    pasos = [
        {
            "fila": ["fila 1", "2  1", 25],
            "explicacion": (
                "Fila 1 de la matriz: 2 entradas + 1 canchita = 25. Todos los puntos de esta "
                "recta cumplen esa ecuación."
            ),
            "marcas": [recta1],
        },
        {
            "fila": ["fila 2", "1  2", 20],
            "explicacion": (
                "Fila 2: 1 entrada + 2 canchitas = 20. Es otra recta, con otra inclinación."
            ),
            "marcas": [recta1, recta2],
        },
        {
            "fila": ["solución", f"{x:g}  {y:g}", "—"],
            "explicacion": (
                f"Las dos rectas se cruzan en ({x:g}, {y:g}): el único punto que cumple las dos "
                f"ecuaciones. Entrada {x:g} soles, canchita {y:g} soles."
            ),
            "marcas": [recta1, recta2, _punto(x, y, f"({x:g}, {y:g})")],
        },
    ]
    return {
        "titulo": "Un sistema de 2 ecuaciones: dos rectas que se cruzan",
        "ejes": {"x": [-0.5, 20.5], "y": [-0.5, 26]},
        "curvas": [],
        "columnas": ["Ecuación", "Coeficientes", "Resultado"],
        "pasos": pasos,
    }


def traza_u00_notacion():
    t = [18, 21, 19, 24, 22]
    delta = diferencias(t)
    pasos = []
    base = [_punto(i, v) for i, v in enumerate(t)]
    for i, d in enumerate(delta):
        pasos.append(
            {
                "fila": [i, t[i], t[i + 1], d, abs(d)],
                "explicacion": (
                    f"Δx_{i} = x_{i + 1} − x_{i} = {t[i + 1]} − {t[i]} = {d}. "
                    + ("Subió" if d > 0 else "Bajó")
                    + f" {abs(d)} grados: |Δx_{i}| = {abs(d)} es el tamaño del cambio, sin signo."
                ),
                "marcas": [
                    {"tipo": "curva", "x": [i, i + 1, i + 1], "y": [t[i], t[i], t[i + 1]]},
                    *base,
                    _punto(i + 1, t[i + 1], f"Δ = {d:+d}"),
                ],
            }
        )
    return {
        "titulo": "Subíndices y Δ: temperaturas x_0 … x_4 y sus cambios",
        "ejes": {"x": [-0.4, 4.6], "y": [16, 26]},
        "curvas": [
            {"etiqueta": "temperaturas", "x": list(range(5)), "y": t, "estilo": "referencia"}
        ],
        "columnas": ["i", "x_i", "x_(i+1)", "Δx_i", "|Δx_i|"],
        "pasos": pasos,
    }


# --- Unidad 1: error, punto flotante y Taylor ------------------------------------------


def traza_u01_error():
    filas = serie_exponencial(0.5, 3)
    exacto = math.exp(0.5)
    pasos = []
    for n, suma, verdadero, aproximado in filas:
        if aproximado is None:
            texto = "Primer término: 1. Todavía no hay valor anterior para estimar el error."
        else:
            texto = (
                f"Con {n} términos: {suma:.6f}. Error aproximado {aproximado:.4f} %, "
                "calculado solo con la suma anterior."
            )
            if aproximado < 0.05:
                texto += " Ya es menor que 0.05 %: tenemos 3 cifras significativas y paramos."
        pasos.append(
            {
                "fila": [n, _r(suma), _r(verdadero), "—" if aproximado is None else _r(aproximado)],
                "explicacion": texto,
                "marcas": [
                    {
                        "tipo": "curva",
                        "x": [f[0] for f in filas[:n]],
                        "y": [_r(f[1]) for f in filas[:n]],
                    },
                    *[_punto(f[0], f[1]) for f in filas[: n - 1]],
                    _punto(n, suma, f"{suma:.4f}"),
                ],
            }
        )
    return {
        "titulo": "e^0.5 sumando términos de la serie: cada término acerca más la suma",
        "ejes": {"x": [0.5, 6.5], "y": [0.92, 1.75]},
        "curvas": [
            {
                "etiqueta": f"valor real {exacto:.6f}",
                "x": [0.5, 6.5],
                "y": [_r(exacto)] * 2,
                "estilo": "referencia",
            }
        ],
        "columnas": ["Términos", "Suma", "Error verdadero %", "Error aproximado %"],
        "pasos": pasos,
    }


def traza_u01_punto_flotante():
    x, bits, pasos = 0.1, "", []
    puntos = []
    for paso in range(1, 13):
        doble = x * 2
        bit = int(doble)
        bits += str(bit)
        x = doble - bit
        acumulado = valor_binario("0." + bits)
        puntos.append((paso, acumulado))
        aporte = f"aporta 1/{2**paso}" if bit else "no aporta nada"
        texto = f"Paso {paso}: ×2 da {doble:.1f}, el bit es {bit} ({aporte}). "
        texto += f"Llevamos 0.{bits} = {acumulado:.6f}."
        if paso == 5:
            texto += " ¡Volvió a aparecer 0.2! El patrón 0011 se repetirá para siempre."
        pasos.append(
            {
                "fila": [paso, f"{doble:.1f}", bit, f"0.{bits}", _r(acumulado)],
                "explicacion": texto,
                "marcas": [
                    {"tipo": "curva", "x": [p for p, _ in puntos], "y": [_r(v) for _, v in puntos]},
                    *[_punto(p, v) for p, v in puntos],
                ],
            }
        )
    return {
        "titulo": "0.1 en binario: los bits se acercan a 0.1 pero nunca llegan",
        "ejes": {"x": [0.5, 12.5], "y": [-0.006, 0.112]},
        "curvas": [{"etiqueta": "0.1", "x": [0.5, 12.5], "y": [0.1, 0.1], "estilo": "referencia"}],
        "columnas": ["Paso", "×2", "Bit", "Binario", "Valor"],
        "pasos": pasos,
    }


def traza_u01_tipos_de_error():
    filas = errores_derivada(lambda x: x * x * x, 3, 1, range(1, 17))
    ks = list(range(1, 17))
    logs = [math.log10(e) for _, e in filas]
    pasos = []
    for i, (k, (_, error)) in enumerate(zip(ks, filas, strict=True)):
        if k <= 7:
            texto = "Domina el truncamiento: si h se divide entre 10, el error también."
        elif k == 8:
            texto = (
                "Cerca del mejor h: el truncamiento ya es pequeño y el redondeo todavía no pesa."
            )
        elif k < 16:
            texto = "Domina el redondeo: f(1 + h) − f(1) resta números casi iguales."
        else:
            texto = "1 + 10⁻¹⁶ es 1 para la computadora: f(1 + h) − f(1) = 0 y la derivada sale 0."
        pasos.append(
            {
                "fila": [f"1e-{k}", f"{error:.1e}", _r(logs[i])],
                "explicacion": f"h = 10^-{k}: error {error:.1e}. {texto}",
                "marcas": [
                    {"tipo": "curva", "x": ks[: i + 1], "y": [_r(v) for v in logs[: i + 1]]},
                    *[_punto(kk, v) for kk, v in zip(ks[:i], logs[:i], strict=True)],
                    _punto(k, logs[i], f"{error:.0e}"),
                ],
            }
        )
    return {
        "titulo": "Derivar con h cada vez más pequeño: el error baja… y luego sube",
        "ejes": {"x": [0.5, 16.5], "y": [-16.2, 1]},
        "curvas": [
            {
                "etiqueta": "solo truncamiento (3h)",
                "x": [1, 16],
                "y": [_r(math.log10(3) - 1), _r(math.log10(3) - 16)],
                "estilo": "referencia",
            }
        ],
        "columnas": ["h", "Error", "Ceros del error (log₁₀)"],
        "pasos": pasos,
    }


def _tramo_visible(f, limite, alto=2.3, puntos=161):
    """Muestras de f en [−L, L], con L el mayor tramo simétrico donde |f| ≤ alto."""
    xs, ys = _muestrear(f, -limite, limite, puntos)
    centro = puntos // 2
    ancho = 0
    while ancho < centro and max(abs(ys[centro - ancho - 1]), abs(ys[centro + ancho + 1])) <= alto:
        ancho += 1
    tramo = slice(centro - ancho, centro + ancho + 1)
    return {"tipo": "curva", "x": xs[tramo], "y": ys[tramo]}


def traza_u01_taylor():
    limite = 2 * math.pi
    x = math.pi / 3
    pasos = []
    for terminos in range(1, 7):
        grado = 2 * (terminos - 1)
        valor = taylor_cos(x, terminos)
        pasos.append(
            {
                "fila": [grado, _r(valor), f"{abs(valor - 0.5):.1e}"],
                "explicacion": (
                    f"Grado {grado}: en x = π/3 vale {valor:.6f} (error {abs(valor - 0.5):.1e}). "
                    "Cerca de 0 el polinomio copia a cos(x); cada término nuevo lo estira un "
                    "poco más lejos."
                ),
                "marcas": [
                    _tramo_visible(lambda t, n=terminos: taylor_cos(t, n), limite),
                    _punto(x, valor, f"{valor:.4f}"),
                ],
            }
        )
    xs, ys = _muestrear(math.cos, -limite, limite, 161)
    return {
        "titulo": "Polinomios de Taylor de cos(x) alrededor de 0",
        "ejes": {"x": [_r(-limite), _r(limite)], "y": [-2.4, 2.4]},
        "curvas": [{"etiqueta": "cos(x)", "x": xs, "y": ys, "estilo": "referencia"}],
        "columnas": ["Grado", "Valor en π/3", "Error"],
        "pasos": pasos,
    }


def traza_u02_biseccion():
    def f(x):
        return x**3 + 4 * x**2 - 10

    _, iteraciones = biseccion_tabla(f, 1, 2, 1e-3)
    xs, ys = _muestrear(f, 0.8, 2.2)
    pasos = []
    for i, it in enumerate(iteraciones, start=1):
        a, b, c, fc = it["a"], it["b"], it["c"], it["fc"]
        izquierda = f(a) * fc < 0
        nuevo = f"[{a:g}, {c:g}]" if izquierda else f"[{c:g}, {b:g}]"
        explicacion = (
            f"Iteración {i}: el punto medio es c = ({a:g} + {b:g}) / 2 = {c:.6g} "
            f"y f(c) = {fc:.4g}. "
            f"El cambio de signo está a la {'izquierda' if izquierda else 'derecha'} de c, "
            f"así que el nuevo intervalo es {nuevo}."
        )
        pasos.append(
            {
                "fila": [i, _r(a), _r(c), _r(b), _r(fc), _r(it["tramo"])],
                "explicacion": explicacion,
                "marcas": [
                    {"tipo": "intervalo", "desde": _r(a), "hasta": _r(b)},
                    {"tipo": "linea_v", "x": _r(a), "etiqueta": "a"},
                    {"tipo": "linea_v", "x": _r(b), "etiqueta": "b"},
                    {"tipo": "punto", "x": _r(c), "y": _r(fc), "etiqueta": "c"},
                ],
            }
        )
    return {
        "titulo": "Bisección sobre f(x) = x³ + 4x² − 10 en el intervalo [1, 2]",
        "ejes": _ejes(xs, ys),
        "curvas": [{"etiqueta": "f(x)", "x": xs, "y": ys}],
        "columnas": ["Iteración", "a", "c", "b", "f(c)", "tamaño"],
        "pasos": pasos,
    }


SUBINDICES = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _x(i):
    """Nombre de la i-ésima aproximación: x₀, x₁, x₂…"""
    return "x" + str(i).translate(SUBINDICES)


def _f_raices(x):
    return x**3 + 4 * x**2 - 10


CERCA = 0.06  # puntos más cercanos que esto (en x) no llevan etiqueta, para que no se pisen


def _etiquetar(x, etiqueta, otros):
    """La etiqueta solo si el punto no está pegado a otro."""
    return etiqueta if all(abs(x - o) >= CERCA for o in otros) else None


def _punto(x, y, etiqueta=None):
    marca = {"tipo": "punto", "x": _r(x), "y": _r(y)}
    if etiqueta:
        marca["etiqueta"] = etiqueta
    return marca


def _recta(x1, y1, x2, y2, desde, hasta):
    """Segmento de la recta que pasa por (x1, y1) y (x2, y2), dibujado entre desde y hasta."""
    m = (y2 - y1) / (x2 - x1)
    return {
        "x": [_r(desde), _r(hasta)],
        "y": [_r(y1 + m * (desde - x1)), _r(y1 + m * (hasta - x1))],
    }


def traza_u02_falsa_posicion():
    f = _f_raices
    _, iteraciones = falsa_posicion_tabla(f, 1, 2, 1e-3)
    xs, ys = _muestrear(f, 0.8, 2.2)
    pasos = []
    for i, it in enumerate(iteraciones, start=1):
        a, b, c, fc = it["a"], it["b"], it["c"], it["fc"]
        izquierda = it["fa"] * fc < 0
        nuevo = f"[{a:.4g}, {c:.4g}]" if izquierda else f"[{c:.4g}, {b:.4g}]"
        explicacion = (
            f"Iteración {i}: la recta que une (a, f(a)) y (b, f(b)) cruza el cero en c = {c:.6g}, "
            f"y f(c) = {fc:.4g}. El cambio de signo está a la "
            f"{'izquierda' if izquierda else 'derecha'} de c, "
            f"así que el nuevo intervalo es {nuevo}."
        )
        recta = _recta(a, it["fa"], b, it["fb"], a, b)
        pasos.append(
            {
                "fila": [i, _r(a), _r(b), _r(c), _r(fc), _r(it["cambio"])],
                "explicacion": explicacion,
                "marcas": [
                    {"tipo": "intervalo", "desde": _r(a), "hasta": _r(b)},
                    {"tipo": "linea_v", "x": _r(a), "etiqueta": "a"},
                    {"tipo": "linea_v", "x": _r(b), "etiqueta": "b"},
                    {"tipo": "curva", "etiqueta": "recta", **recta},
                    {"tipo": "punto", "x": _r(c), "y": 0, "etiqueta": "c"},
                    {"tipo": "punto", "x": _r(c), "y": _r(fc)},
                ],
            }
        )
    return {
        "titulo": "Falsa posición sobre f(x) = x³ + 4x² − 10 en el intervalo [1, 2]",
        "ejes": _ejes(xs, ys),
        "curvas": [{"etiqueta": "f(x)", "x": xs, "y": ys}],
        "columnas": ["Iteración", "a", "b", "c", "f(c)", "cambio"],
        "pasos": pasos,
    }


def traza_u02_punto_fijo():
    def g(x):
        return math.sqrt(10 / (4 + x))

    _, iteraciones = punto_fijo_tabla(g, 1.5, 1e-3)
    desde, hasta = 1.28, 1.56
    xs, ys = _muestrear(g, desde, hasta)
    camino = [(iteraciones[0]["x"], iteraciones[0]["x"])]  # telaraña: empieza sobre y = x
    pasos = []
    for i, it in enumerate(iteraciones, start=1):
        x, gx = it["x"], it["gx"]
        camino += [(x, gx), (gx, gx)]  # subir/bajar hasta g, luego ir hasta y = x
        explicacion = (
            f"Iteración {i}: entra {_x(i - 1)} = {x:.6g} y sale g({_x(i - 1)}) = {gx:.6g}. "
            f"Se movió {it['cambio']:.4g}. La salida es la próxima entrada: "
            "por eso el camino vuelve a la diagonal y = x."
        )
        pasos.append(
            {
                "fila": [i, _r(x), _r(gx), _r(it["cambio"])],
                "explicacion": explicacion,
                "marcas": [
                    {
                        "tipo": "curva",
                        "etiqueta": "camino",
                        "x": [_r(px) for px, _ in camino],
                        "y": [_r(py) for _, py in camino],
                    },
                    {"tipo": "punto", "x": _r(x), "y": _r(gx), "etiqueta": _x(i)},
                ],
            }
        )
    return {
        "titulo": "Punto fijo con g(x) = √(10 / (4 + x)) empezando en x₀ = 1.5",
        "ejes": {"x": [desde, hasta], "y": [desde, hasta]},
        "curvas": [
            {"etiqueta": "g(x)", "x": xs, "y": ys},
            {"etiqueta": "y = x", "x": [desde, hasta], "y": [desde, hasta], "estilo": "referencia"},
        ],
        "columnas": ["Iteración", "x", "g(x)", "cambio"],
        "pasos": pasos,
    }


def traza_u02_newton_raphson():
    f = _f_raices

    def derivada(x):
        return 3 * x**2 + 8 * x

    _, iteraciones = newton_raphson_tabla(f, derivada, 2, 1e-3)
    xs, ys = _muestrear(f, 0.8, 2.2)
    pasos = []
    for i, it in enumerate(iteraciones, start=1):
        x, fx, dfx, nuevo = it["x"], it["fx"], it["dfx"], it["x_nuevo"]
        explicacion = (
            f"Iteración {i}: en {_x(i - 1)} = {x:.6g} la curva vale {fx:.4g} y su pendiente es "
            f"{dfx:.4g}. Seguimos la tangente hasta el cero: "
            f"{_x(i)} = {x:.6g} − {fx:.4g} / {dfx:.4g} = {nuevo:.6g}."
        )
        margen = 0.12
        tangente = _recta(x, fx, nuevo, 0, min(x, nuevo) - margen, max(x, nuevo) + margen)
        pasos.append(
            {
                "fila": [i, _r(x), _r(fx), _r(dfx), _r(nuevo), _r(it["cambio"])],
                "explicacion": explicacion,
                "marcas": [
                    {"tipo": "curva", "etiqueta": "tangente", **tangente},
                    {"tipo": "linea_v", "x": _r(x)},
                    _punto(x, fx, _etiquetar(x, _x(i - 1), [nuevo])),
                    _punto(nuevo, 0, _x(i)),
                ],
            }
        )
    return {
        "titulo": "Newton-Raphson sobre f(x) = x³ + 4x² − 10 empezando en x₀ = 2",
        "ejes": _ejes(xs, ys),
        "curvas": [{"etiqueta": "f(x)", "x": xs, "y": ys}],
        "columnas": ["Iteración", "x", "f(x)", "f′(x)", "x nuevo", "cambio"],
        "pasos": pasos,
    }


def traza_u02_secante():
    f = _f_raices
    _, iteraciones = secante_tabla(f, 1, 2, 1e-3)
    xs, ys = _muestrear(f, 0.8, 2.2)
    pasos = []
    for i, it in enumerate(iteraciones, start=1):
        x0, x1, x2 = it["x0"], it["x1"], it["x2"]
        explicacion = (
            f"Iteración {i}: la recta que pasa por {_x(i - 1)} = {x0:.6g} y {_x(i)} = {x1:.6g} "
            f"cruza el cero en {_x(i + 1)} = {x2:.6g}, donde f vale {it['fx2']:.4g}. "
            f"Ahora olvidamos {_x(i - 1)} y seguimos con los dos últimos puntos."
        )
        izquierda, derecha = min(x0, x1, x2) - 0.08, max(x0, x1, x2) + 0.08
        recta = _recta(x0, it["fx0"], x1, it["fx1"], izquierda, derecha)
        pasos.append(
            {
                "fila": [i, _r(x0), _r(x1), _r(x2), _r(it["fx2"]), _r(it["cambio"])],
                "explicacion": explicacion,
                "marcas": [
                    {"tipo": "curva", "etiqueta": "secante", **recta},
                    _punto(x0, it["fx0"], _etiquetar(x0, _x(i - 1), [x1, x2])),
                    _punto(x1, it["fx1"], _etiquetar(x1, _x(i), [x0, x2])),
                    _punto(x2, 0, _x(i + 1)),
                ],
            }
        )
    return {
        "titulo": "Secante sobre f(x) = x³ + 4x² − 10 empezando con x₀ = 1 y x₁ = 2",
        "ejes": _ejes(xs, ys),
        "curvas": [{"etiqueta": "f(x)", "x": xs, "y": ys}],
        "columnas": ["Iteración", "anterior", "actual", "nuevo", "f(nuevo)", "cambio"],
        "pasos": pasos,
    }


# ---------- Unidad 3: con 2 incógnitas, cada ecuación es una recta ----------


def _texto_ecuacion(a, b, c):
    """a·x + b·y = c como texto legible: '2x − y = 0'."""

    def termino(coef, var, primero):
        if coef == 0:
            return ""
        signo = "−" if coef < 0 else ("" if primero else "+")
        valor = abs(coef)
        numero = "" if valor == 1 else f"{valor:g}"
        return f"{signo} {numero}{var}".strip() if not primero else f"{signo}{numero}{var}"

    partes = [t for t in (termino(a, "x", True), termino(b, "y", a == 0)) if t]
    izquierda = " ".join(partes) if partes else "0"
    derecha = f"{c:g}".replace("-", "−")
    return f"{izquierda} = {derecha}"


def _recta_ecuacion(a, b, c, ejes):
    """Segmento de la recta a·x + b·y = c dentro de los ejes (vertical si b = 0)."""
    (x0, x1), (y0, y1) = ejes["x"], ejes["y"]
    if b == 0:
        return {"x": [_r(c / a), _r(c / a)], "y": [y0, y1]}
    return {"x": [x0, x1], "y": [_r((c - a * x0) / b), _r((c - a * x1) / b)]}


def _pasos_rectas(estados, ejes, punto=None):
    """Un paso por estado (ecuaciones, explicación, operación): dibuja las rectas actuales."""
    pasos = []
    for i, (ecuaciones, explicacion, operacion) in enumerate(estados):
        marcas = [{"tipo": "curva", **_recta_ecuacion(a, b, c, ejes)} for a, b, c in ecuaciones]
        if punto:
            marcas.append(_punto(punto[0], punto[1], "solución" if i == len(estados) - 1 else None))
        fila = [i, operacion] + [_texto_ecuacion(*e) for e in ecuaciones]
        pasos.append({"fila": fila, "explicacion": explicacion, "marcas": marcas})
    return pasos


EJES_U3 = {"x": [-1, 3.5], "y": [-1.6, 4]}
SISTEMA_2X2 = [(1, 1, 3), (2, -1, 0)]  # x + y = 3, 2x − y = 0 → (1, 2)


def _rectas_fijas(ecuaciones, ejes, estilo="referencia"):
    return [
        {"etiqueta": f"ecuación {i} al inicio", **_recta_ecuacion(a, b, c, ejes), "estilo": estilo}
        for i, (a, b, c) in enumerate(ecuaciones, start=1)
    ]


def traza_u03_gauss():
    estados = [
        (
            SISTEMA_2X2,
            "Inicio: cada ecuación es una recta. La solución es el punto donde se cruzan.",
            "—",
        ),
        (
            [(1, 1, 3), (0, -3, -6)],
            "Restamos 2 veces la ecuación 1 a la ecuación 2: desaparece la x. La recta 2 gira "
            "y queda horizontal, pero sigue pasando por el mismo cruce.",
            "E2 − 2·E1",
        ),
        (
            [(1, 1, 3), (0, -3, -6)],
            "Sustitución hacia atrás: de −3y = −6 sale y = 2; en x + y = 3 queda x = 1. "
            "La solución es (1, 2).",
            "despejar",
        ),
    ]
    return {
        "titulo": "Con 2 incógnitas se puede dibujar: Gauss en x + y = 3, 2x − y = 0",
        "ejes": EJES_U3,
        "curvas": _rectas_fijas(SISTEMA_2X2, EJES_U3),
        "columnas": ["Paso", "Operación", "Ecuación 1", "Ecuación 2"],
        "pasos": _pasos_rectas(estados, EJES_U3, (1, 2)),
    }


def traza_u03_gauss_jordan():
    estados = [
        (SISTEMA_2X2, "Inicio: dos rectas que se cruzan en la solución.", "—"),
        (
            [(1, 1, 3), (0, -3, -6)],
            "Eliminamos la x de la ecuación 2 (E2 − 2·E1): su recta queda horizontal.",
            "E2 − 2·E1",
        ),
        (
            [(1, 1, 3), (0, 1, 2)],
            "Dividimos la ecuación 2 por −3 para que su pivote sea 1: y = 2.",
            "E2 ÷ (−3)",
        ),
        (
            [(1, 0, 1), (0, 1, 2)],
            "Gauss-Jordan también elimina HACIA ARRIBA: E1 − E2 deja x = 1. "
            "Ahora una recta es vertical y la otra horizontal: la solución se lee directamente.",
            "E1 − E2",
        ),
    ]
    return {
        "titulo": "Con 2 incógnitas se puede dibujar: Gauss-Jordan en x + y = 3, 2x − y = 0",
        "ejes": EJES_U3,
        "curvas": _rectas_fijas(SISTEMA_2X2, EJES_U3),
        "columnas": ["Paso", "Operación", "Ecuación 1", "Ecuación 2"],
        "pasos": _pasos_rectas(estados, EJES_U3, (1, 2)),
    }


def traza_u03_lu():
    A = [[1, 1], [2, -1]]
    L, U = factorizar_lu(A)
    pasos = []
    for i, b in enumerate([[3, 0], [4, 2], [1, 5]], start=1):
        x, y = resolver_lu(L, U, b)
        ecuaciones = [(1, 1, b[0]), (2, -1, b[1])]
        explicacion = (
            f"b = ({b[0]:g}, {b[1]:g}): con la MISMA factorización L·U, dos sustituciones dan "
            f"x = {x:g}, y = {y:g}. Las rectas se desplazan sin girar, porque A no cambió."
        )
        marcas = [
            {"tipo": "curva", **_recta_ecuacion(a, bb, c, EJES_U3)} for a, bb, c in ecuaciones
        ]
        marcas.append(_punto(x, y, f"({x:g}, {y:g})"))
        pasos.append(
            {
                "fila": [i, f"({b[0]:g}, {b[1]:g})", _r(x), _r(y)],
                "explicacion": explicacion,
                "marcas": marcas,
            }
        )
    return {
        "titulo": "Una factorización, muchos b: A = [[1, 1], [2, −1]] con tres b distintos",
        "ejes": EJES_U3,
        "curvas": _rectas_fijas(SISTEMA_2X2, EJES_U3),
        "columnas": ["Paso", "b", "x", "y"],
        "pasos": pasos,
    }


def traza_u03_condicion():
    A = [[1, 1], [1, 1.01]]
    ejes = {"x": [-1, 3], "y": [-1, 3]}
    condicion = numero_condicion(A)
    pasos = []
    for i, b2 in enumerate([2.01, 2.02, 2.00], start=1):
        det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        x = (2 * A[1][1] - A[0][1] * b2) / det
        y = (A[0][0] * b2 - A[1][0] * 2) / det
        if i == 1:
            explicacion = (
                f"Original: las rectas son casi paralelas y se cruzan en (1, 1). "
                f"Número de condición ≈ {condicion:.0f}."
            )
        else:
            explicacion = (
                f"Cambiamos b₂ de 2.01 a {b2:.2f} (menos de 0.5 %): el cruce salta hasta "
                f"({x:.3g}, {y:.3g}). Un error minúsculo en los datos, "
                "un error enorme en la solución."
            )
        marcas = [
            {"tipo": "curva", **_recta_ecuacion(1, 1, 2, ejes)},
            {"tipo": "curva", **_recta_ecuacion(1, 1.01, b2, ejes)},
            _punto(x, y, f"({x:.3g}, {y:.3g})"),
        ]
        pasos.append(
            {"fila": [i, f"{b2:.2f}", _r(x), _r(y)], "explicacion": explicacion, "marcas": marcas}
        )
    return {
        "titulo": "Sistema mal condicionado: x + y = 2, x + 1.01y = b₂ (rectas casi paralelas)",
        "ejes": ejes,
        "curvas": _rectas_fijas([(1, 1, 2), (1, 1.01, 2.01)], ejes),
        "columnas": ["Paso", "b₂", "x", "y"],
        "pasos": pasos,
    }


SISTEMA_ITERATIVO = ([[4, 1], [1, 3]], [6, 7])  # 4x + y = 6, x + 3y = 7 → (1, 2)
EJES_ITERATIVOS = {"x": [-0.2, 2.2], "y": [-0.2, 2.8]}


def _traza_iterativa(nombre, resultado, caminos, explicar):
    A, b = SISTEMA_ITERATIVO
    pasos = []
    camino = [(0.0, 0.0)]
    for i, it in enumerate(resultado, start=1):
        camino += caminos(it)
        x, y = it["x"]
        pasos.append(
            {
                "fila": [i, _r(x), _r(y), _r(it["cambio"])],
                "explicacion": explicar(i, it),
                "marcas": [
                    {
                        "tipo": "curva",
                        "x": [_r(p[0]) for p in camino],
                        "y": [_r(p[1]) for p in camino],
                    },
                    _punto(x, y, f"paso {i}" if i <= 2 else None),
                ],
            }
        )
    curvas = [
        {"etiqueta": f"ecuación {i}", **_recta_ecuacion(*A[i - 1], b[i - 1], EJES_ITERATIVOS)}
        for i in (1, 2)
    ]
    return {
        "titulo": f"Con 2 incógnitas se puede dibujar: {nombre} en 4x + y = 6, x + 3y = 7",
        "ejes": EJES_ITERATIVOS,
        "curvas": curvas,
        "columnas": ["Iteración", "x", "y", "cambio"],
        "pasos": pasos,
    }


def traza_u03_jacobi():
    A, b = SISTEMA_ITERATIVO
    _, iteraciones = jacobi(A, b, [0, 0], 0.01)

    def explicar(i, it):
        x, y = it["x"]
        return (
            f"Iteración {i}: x se despeja de la ecuación 1 y y de la ecuación 2, las dos con los "
            f"valores ANTERIORES. Nuevo punto: ({x:.4g}, {y:.4g}). Cambio: {it['cambio']:.3g}."
        )

    return _traza_iterativa("Jacobi", iteraciones, lambda it: [tuple(it["x"])], explicar)


def traza_u03_gauss_seidel():
    A, b = SISTEMA_ITERATIVO
    _, iteraciones = gauss_seidel(A, b, [0, 0], 0.01)

    def explicar(i, it):
        x, y = it["x"]
        return (
            f"Iteración {i}: primero x (con la y anterior): el camino va de lado hasta la recta 1. "
            f"Luego y, YA con la x nueva: sube o baja hasta la recta 2. "
            f"Punto: ({x:.4g}, {y:.4g}). Cambio: {it['cambio']:.3g}."
        )

    return _traza_iterativa(
        "Gauss-Seidel", iteraciones, lambda it: [tuple(p) for p in it["intermedios"]], explicar
    )


# ---------- Unidad 4: interpolación ----------

DATOS_U4 = ([0, 1, 2, 3], [1, 3, 3, 7])  # p(x) = x³ − 4x² + 5x + 1
EJES_U4 = {"x": [-0.25, 3.25], "y": [-1.5, 8]}


def _puntos_datos(xs, ys, resaltar=()):
    return [
        _punto(x, y, f"({x:g}, {y:g})" if i in resaltar else None)
        for i, (x, y) in enumerate(zip(xs, ys, strict=True))
    ]


def _curva_de(f, desde, hasta, puntos=81):
    xs, ys = _muestrear(f, desde, hasta, puntos)
    return {"tipo": "curva", "x": xs, "y": ys}


def _polinomio_final():
    xs, ys = DATOS_U4
    coef = vandermonde(xs, ys)
    xm, ym = _muestrear(lambda x: evaluar_polinomio(coef, x), -0.25, 3.25)
    return {"etiqueta": "polinomio con los 4 puntos", "x": xm, "y": ym, "estilo": "referencia"}


def _texto_polinomio(coef):
    partes = []
    for j, a in enumerate(coef):
        if abs(a) < 1e-12:
            continue
        potencia = "" if j == 0 else ("x" if j == 1 else f"x{'²³'[j - 2]}")
        numero = f"{abs(a):g}"
        if potencia and numero == "1":
            numero = ""
        signo = "−" if a < 0 else "+"
        partes.append((signo, numero + potencia))
    if not partes:
        return "0"
    texto = ("−" if partes[0][0] == "−" else "") + partes[0][1]
    return texto + "".join(f" {signo} {termino}" for signo, termino in partes[1:])


def traza_u04_vandermonde():
    xs, ys = DATOS_U4
    pasos = []
    for k in range(1, len(xs) + 1):
        coef = vandermonde(xs[:k], ys[:k])
        completo = coef + [0] * (len(xs) - k)
        grado = ["una constante", "una recta", "una parábola", "una cúbica"][k - 1]
        pasos.append(
            {
                "fila": [k] + [_r(a) for a in completo],
                "explicacion": (
                    f"Con {k} punto{'s' if k > 1 else ''} el polinomio es {grado}: "
                    f"p(x) = {_texto_polinomio(coef)}. "
                    + (
                        "Fíjate en la tabla: al agregar un punto cambian TODOS los coeficientes."
                        if k > 1
                        else "Con un solo punto basta una constante: una recta horizontal."
                    )
                ),
                "marcas": [
                    _curva_de(lambda x, c=coef: evaluar_polinomio(c, x), -0.25, 3.25),
                    *_puntos_datos(xs[:k], ys[:k], resaltar=(k - 1,)),
                ],
            }
        )
    return {
        "titulo": "Vandermonde: un punto más, un grado más (datos (0, 1), (1, 3), (2, 3), (3, 7))",
        "ejes": EJES_U4,
        "curvas": [_polinomio_final()],
        "columnas": ["Puntos", "a₀", "a₁", "a₂", "a₃"],
        "pasos": pasos,
    }


def traza_u04_diferencias_divididas():
    xs, ys = DATOS_U4
    coef = coeficientes_newton(xs, ys)
    terminos = ["1", "2x", "−x(x − 1)", "+x(x − 1)(x − 2)"]
    pasos = []
    for k in range(1, len(xs) + 1):
        parcial = coef[:k]
        numero = f"{coef[k - 1]:g}".replace("-", "−")
        pasos.append(
            {
                "fila": [k, terminos[k - 1], _r(coef[k - 1])],
                "explicacion": (
                    f"Con {k} punto{'s' if k > 1 else ''}: "
                    + (
                        "p₀(x) = 1, la altura del primer punto."
                        if k == 1
                        else f"se SUMA un término nuevo, c{_x(k - 1)[1:]} = {numero}, "
                        "que vale 0 en los puntos anteriores. Lo ya calculado no cambia."
                    )
                ),
                "marcas": [
                    _curva_de(lambda x, c=parcial: evaluar_newton(xs, c, x), -0.25, 3.25),
                    *_puntos_datos(xs[:k], ys[:k], resaltar=(k - 1,)),
                ],
            }
        )
    return {
        "titulo": "Newton: cada punto nuevo agrega un término, sin rehacer los anteriores",
        "ejes": EJES_U4,
        "curvas": [_polinomio_final()],
        "columnas": ["Puntos", "Término nuevo", "Coeficiente"],
        "pasos": pasos,
    }


def traza_u04_lagrange():
    xs, ys = DATOS_U4
    pasos = []
    for i in range(len(xs)):
        valor = ys[i] * base_lagrange(xs, i, 1.5)
        pasos.append(
            {
                "fila": [f"y{_x(i)[1:]}·L{_x(i)[1:]}(x)", _r(valor)],
                "explicacion": (
                    f"Término {i + 1}: {ys[i]}·L{_x(i)[1:]}(x). Pasa por ({xs[i]}, {ys[i]}) "
                    "y vale 0 en las demás x: es un interruptor encendido solo en su punto."
                ),
                "marcas": [
                    _curva_de(lambda x, i=i: ys[i] * base_lagrange(xs, i, x), -0.25, 3.25),
                    *[_punto(xj, 0) for j, xj in enumerate(xs) if j != i],
                    _punto(xs[i], ys[i], f"({xs[i]}, {ys[i]})"),
                ],
            }
        )
    total = sum(ys[i] * base_lagrange(xs, i, 1.5) for i in range(len(xs)))
    pasos.append(
        {
            "fila": ["suma", _r(total)],
            "explicacion": (
                "Suma de los 4 términos: en cada punto, solo su término vale algo, así que la "
                f"suma pasa por los 4. En x = 1.5 da {total:g}, igual que Newton y Vandermonde."
            ),
            "marcas": [
                _curva_de(
                    lambda x: sum(ys[i] * base_lagrange(xs, i, x) for i in range(len(xs))),
                    -0.25,
                    3.25,
                ),
                *_puntos_datos(xs, ys),
                _punto(1.5, total, f"p(1.5) = {total:g}"),
            ],
        }
    )
    return {
        "titulo": "Lagrange: un término por punto, y la suma pasa por todos",
        "ejes": EJES_U4,
        "curvas": [_polinomio_final()],
        "columnas": ["Término", "valor en x = 1.5"],
        "pasos": pasos,
    }


def traza_u04_trazador_lineal():
    xs, ys = DATOS_U4
    pasos = []
    for i in range(len(xs) - 1):
        pendiente = (ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i])
        pasos.append(
            {
                "fila": [i + 1, f"[{xs[i]}, {xs[i + 1]}]", _r(pendiente)],
                "explicacion": (
                    f"Tramo {i + 1}: la recta de ({xs[i]}, {ys[i]}) a ({xs[i + 1]}, {ys[i + 1]}), "
                    f"con pendiente ({ys[i + 1]} − {ys[i]}) / ({xs[i + 1]} − {xs[i]}) = "
                    f"{pendiente:g}."
                ),
                "marcas": [
                    {"tipo": "curva", "x": xs[: i + 2], "y": ys[: i + 2]},
                    *_puntos_datos(xs, ys),
                    _punto(1.5, 3, "S(1.5) = 3") if i == 1 else _punto(xs[i + 1], ys[i + 1]),
                ],
            }
        )
    return {
        "titulo": "Trazador lineal: una recta por tramo (comparado con el polinomio)",
        "ejes": EJES_U4,
        "curvas": [_polinomio_final()],
        "columnas": ["Tramo", "Intervalo", "Pendiente"],
        "pasos": pasos,
    }


def traza_u04_trazador_cubico():
    xs, ys = DATOS_U4
    tramos = trazador_cubico_natural(xs, ys)
    pasos = []
    for i, (a, b, c, d) in enumerate(tramos):
        pasos.append(
            {
                "fila": [i + 1, _r(a), _r(b), _r(c), _r(d)],
                "explicacion": (
                    f"Tramo {i + 1}, de x = {xs[i]} a x = {xs[i + 1]}: una cúbica propia. "
                    + (
                        "Empieza sin curvatura (c = 0): eso significa «natural»."
                        if i == 0
                        else f"Empalma con el tramo anterior en x = {xs[i]} con la misma "
                        "pendiente y la misma curvatura: no se nota la unión."
                    )
                ),
                "marcas": [
                    _curva_de(lambda x: evaluar_trazador(xs, tramos, x), 0, xs[i + 1], 30 * i + 31),
                    *_puntos_datos(xs, ys, resaltar=(i + 1,)),
                ],
            }
        )
    return {
        "titulo": "Trazador cúbico natural: una cúbica por tramo, unidas sin quiebres",
        "ejes": EJES_U4,
        "curvas": [_polinomio_final()],
        "columnas": ["Tramo", "a", "b", "c", "d"],
        "pasos": pasos,
    }


def traza_u04_parametrica():
    puntos = [(0, 0), (2, 2), (0, 2), (2, 0)]
    xs, ys = curva_parametrica(puntos, 20)
    pasos = []
    for k in range(1, len(puntos)):
        x, y = punto_parametrico(puntos, k)
        pasos.append(
            {
                "fila": [f"0 a {k}", _r(x), _r(y)],
                "explicacion": (
                    f"t de 0 a {k}: el lápiz avanza del punto 0 al punto {k}, ({x:g}, {y:g}). "
                    + (
                        "La curva vuelve hacia la izquierda: ninguna función y(x) puede hacer eso."
                        if k == 2
                        else "Se cruza a sí misma: tampoco es una función."
                        if k == 3
                        else "x(t) e y(t) se calculan por separado, cada una con Lagrange."
                    )
                ),
                "marcas": [
                    {
                        "tipo": "curva",
                        "x": [_r(v) for v in xs[: 20 * k + 1]],
                        "y": [_r(v) for v in ys[: 20 * k + 1]],
                    },
                    *[
                        _punto(px, py, f"t = {j}" if j == k else None)
                        for j, (px, py) in enumerate(puntos)
                    ],
                ],
            }
        )
    return {
        "titulo": "Curva paramétrica por (0, 0) → (2, 2) → (0, 2) → (2, 0)",
        "ejes": {"x": [-0.5, 2.6], "y": [-0.3, 2.6]},
        "curvas": [],
        "columnas": ["t", "x(t)", "y(t)"],
        "pasos": pasos,
    }


# ---------- Unidad 5: integración y derivación ----------


def _potencia(t):
    return math.sin(math.pi * t / 12)


ENERGIA_EXACTA = 24 / math.pi
EJES_U5 = {"x": [-0.5, 12.5], "y": [-0.12, 1.15]}


def _curva_potencia():
    xs, ys = _muestrear(_potencia, 0, 12)
    return {"etiqueta": "potencia real P(t)", "x": xs, "y": ys, "estilo": "referencia"}


def _piezas(n, grado):
    """Curva hecha de polinomios de interpolación de `grado`, cada `grado` tramos."""
    h = 12 / n
    xs, ys = [], []
    for inicio in range(0, n, grado):
        nodos = [(inicio + k) * h for k in range(grado + 1)]
        valores = [_potencia(t) for t in nodos]
        for k in range(21):
            t = nodos[0] + k * (nodos[-1] - nodos[0]) / 20
            xs.append(_r(t))
            ys.append(_r(lagrange(nodos, valores, t)))
    return {"tipo": "curva", "x": xs, "y": ys}


def _nodos(n):
    h = 12 / n
    return [_punto(i * h, _potencia(i * h)) for i in range(n + 1)]


def _paso_regla(n, valor, explicacion, marcas):
    return {
        "fila": [n, _r(12 / n), _r(valor), _r(valor - ENERGIA_EXACTA)],
        "explicacion": f"{explicacion} Resultado: {valor:.4f} kWh (exacto: {ENERGIA_EXACTA:.4f}).",
        "marcas": marcas,
    }


def _traza_regla(titulo, ns, regla, grado, explicar):
    pasos = [
        _paso_regla(n, regla(_potencia, 0, 12, n), explicar(n), [_piezas(n, grado), *_nodos(n)])
        for n in ns
    ]
    return {
        "titulo": titulo,
        "ejes": EJES_U5,
        "curvas": [_curva_potencia()],
        "columnas": ["Tramos n", "h (horas)", "Energía (kWh)", "Error"],
        "pasos": pasos,
    }


def traza_u05_trapecio():
    def explicar(n):
        if n == 1:
            return (
                "Con 1 tramo, el trapecio une (0, 0) con (12, 0): ¡área cero! Los extremos "
                "no ven la curva."
            )
        return f"Con {n} tramos de {12 / n:g} h, cada trozo de curva se cambia por una recta."

    return _traza_regla(
        "Trapecio: energía del panel = área bajo P(t) = sen(πt/12)",
        [1, 2, 3, 6, 12],
        trapecio,
        1,
        explicar,
    )


def traza_u05_simpson_13():
    def explicar(n):
        return f"Con {n} tramos: {n // 2} parábola{'s' if n > 2 else ''}, una cada dos tramos."

    return _traza_regla(
        "Simpson 1/3: una parábola cada dos tramos", [2, 4, 6, 12], simpson_13, 2, explicar
    )


def traza_u05_simpson_38():
    def explicar(n):
        return f"Con {n} tramos: {n // 3} cúbica{'s' if n > 3 else ''}, una cada tres tramos."

    return _traza_regla(
        "Simpson 3/8: una cúbica cada tres tramos", [3, 6, 12], simpson_38, 3, explicar
    )


def traza_u05_cuadratura_gauss():
    pasos = []
    for k in sorted(GAUSS_LEGENDRE):
        nodos = [6 + 6 * t for t in GAUSS_LEGENDRE[k][0]]
        valores = [_potencia(t) for t in nodos]
        xs, ys = _muestrear(lambda t, n=nodos, v=valores: lagrange(n, v, t), 0, 12, 61)
        valor = cuadratura_gauss(_potencia, 0, 12, k)
        lista = ", ".join(f"{t:.2f}" for t in nodos)
        pasos.append(
            {
                "fila": [k, lista, _r(valor), _r(valor - ENERGIA_EXACTA)],
                "explicacion": (
                    f"Con {k} punto{'s' if k > 1 else ''} en t = {lista}. La curva gruesa pasa "
                    f"por {'ese punto' if k == 1 else 'esos puntos'} y su área es la estimación: "
                    f"{valor:.4f} kWh."
                ),
                "marcas": [
                    {"tipo": "curva", "x": xs, "y": ys},
                    *[_punto(t, v) for t, v in zip(nodos, valores, strict=True)],
                ],
            }
        )
    return {
        "titulo": "Cuadratura de Gauss: pocos puntos, en lugares elegidos",
        "ejes": {"x": [-0.5, 12.5], "y": [-0.3, 1.35]},
        "curvas": [_curva_potencia()],
        "columnas": ["Puntos", "Dónde (t)", "Energía (kWh)", "Error"],
        "pasos": pasos,
    }


def traza_u05_integral_doble():
    def loma(x, y):
        return math.exp(-(x * x + y * y))

    fila_exacta = math.sqrt(math.pi) / 2 * math.erf(1)  # ∫₀¹ e^(−y²) dy
    exacta = fila_exacta**2
    xs_ref, ys_ref = _muestrear(lambda x: math.exp(-x * x) * fila_exacta, 0, 1)
    pasos = []
    for n in [1, 2, 4, 8]:
        nodos = [i / n for i in range(n + 1)]
        cortes = [trapecio(lambda y, x=x: loma(x, y), 0, 1, n) for x in nodos]
        valor = integral_doble_trapecio(loma, 0, 1, 0, 1, n, n)
        pasos.append(
            {
                "fila": [n, (n + 1) ** 2, _r(valor), _r(valor - exacta)],
                "explicacion": (
                    f"{n} tramo{'s' if n > 1 else ''} por lado ({(n + 1) ** 2} alturas). Cada "
                    "punto es el área de un corte de la loma (trapecio en y); la línea los une "
                    f"y su área (trapecio en x) es el volumen: {valor:.4f}."
                ),
                "marcas": [
                    {"tipo": "curva", "x": nodos, "y": [_r(c) for c in cortes]},
                    *[_punto(x, c) for x, c in zip(nodos, cortes, strict=True)],
                ],
            }
        )
    return {
        "titulo": "Integral doble: área de cada corte de la loma, y luego área de los cortes",
        "ejes": {"x": [-0.03, 1.03], "y": [0, 0.85]},
        "curvas": [
            {
                "etiqueta": "área exacta de cada corte",
                "x": xs_ref,
                "y": ys_ref,
                "estilo": "referencia",
            }
        ],
        "columnas": ["Tramos por lado", "Alturas usadas", "Volumen", "Error"],
        "pasos": pasos,
    }


def traza_u05_diferenciacion():
    exacta = math.pi / 12 * math.cos(math.pi / 3)
    t0 = 4
    casos = [
        ("adelante", 2, diferencia_adelante, (t0, t0 + 2)),
        ("atrás", 2, diferencia_atras, (t0 - 2, t0)),
        ("central", 2, diferencia_central, (t0 - 2, t0 + 2)),
        ("central", 1, diferencia_central, (t0 - 1, t0 + 1)),
        ("central", 0.5, diferencia_central, (t0 - 0.5, t0 + 0.5)),
    ]
    tangente = _recta(t0, _potencia(t0), t0 + 1, _potencia(t0) + exacta, 0, 9)
    pasos = []
    for nombre, h, formula, (izq, der) in casos:
        m = formula(_potencia, t0, h)
        pasos.append(
            {
                "fila": [nombre, h, _r(m), _r(m - exacta)],
                "explicacion": (
                    f"Diferencia {nombre} con h = {h:g}: pendiente de la recta que une "
                    f"t = {izq:g} y t = {der:g}. Da {m:.4f}; la tangente real (punteada) "
                    f"tiene pendiente {exacta:.4f}."
                ),
                "marcas": [
                    {"tipo": "curva", **_recta(izq, _potencia(izq), der, _potencia(der), 0, 9)},
                    _punto(izq, _potencia(izq)),
                    _punto(der, _potencia(der)),
                    _punto(t0, _potencia(t0), "t = 4" if nombre != "central" else None),
                ],
            }
        )
    xs, ys = _muestrear(_potencia, 0, 9)
    return {
        "titulo": "Pendiente de P(t) en t = 4 h con rectas que pasan por puntos cercanos",
        "ejes": {"x": [0, 9], "y": [-0.1, 1.4]},
        "curvas": [
            {"etiqueta": "potencia P(t)", "x": xs, "y": ys},
            {"etiqueta": "tangente real", **tangente, "estilo": "referencia"},
        ],
        "columnas": ["Fórmula", "h", "Pendiente", "Error"],
        "pasos": pasos,
    }


# ---------- Unidad 6: ecuaciones diferenciales ordinarias ----------


def _cafe(t, temperatura):
    return -0.1 * (temperatura - 20)


def _cafe_curvatura(t, temperatura):
    return 0.01 * (temperatura - 20)


def _cafe_exacto(t):
    return 20 + 70 * math.exp(-0.1 * t)


EJES_U6 = {"x": [-0.3, 10.3], "y": [38, 93]}


def _curva_cafe():
    xs, ys = _muestrear(_cafe_exacto, 0, 10)
    return {"etiqueta": "temperatura exacta", "x": xs, "y": ys, "estilo": "referencia"}


def _traza_cafe(titulo, ts, ys, pieza, explicar, columnas=None, fila=None):
    """Una traza por paso: el camino recorrido hasta ahora, hecho de piezas."""
    pasos = []
    camino_x, camino_y = [_r(ts[0])], [_r(ys[0])]
    for i in range(1, len(ts)):
        px, py = pieza(ts[i - 1], ys[i - 1], ts[i] - ts[i - 1])
        camino_x += px
        camino_y += py
        error = ys[i] - _cafe_exacto(ts[i])
        pasos.append(
            {
                "fila": fila(i) if fila else [ts[i], _r(ys[i]), _r(_cafe_exacto(ts[i])), _r(error)],
                "explicacion": explicar(i),
                "marcas": [
                    {"tipo": "curva", "x": list(camino_x), "y": list(camino_y)},
                    *[_punto(t, y) for t, y in zip(ts[:i], ys[:i], strict=True)],
                    _punto(ts[i], ys[i], f"{ys[i]:.2f} °C"),
                ],
            }
        )
    return {
        "titulo": titulo,
        "ejes": EJES_U6,
        "curvas": [_curva_cafe()],
        "columnas": columnas or ["t (min)", "T calculada", "T exacta", "Error"],
        "pasos": pasos,
    }


def _pieza_recta(t, y, h):
    return [_r(t + h)], [_r(paso_euler(_cafe, t, y, h))]


def traza_u06_euler():
    ts, ys = _avanzar_lista(paso_euler, 2, 5)

    def explicar(i):
        m = _cafe(ts[i - 1], ys[i - 1])
        return (
            f"Paso {i}: en T = {ys[i - 1]:.2f} °C la pendiente es {m:.3f} °C/min. Avanzamos "
            f"recto 2 minutos: T = {ys[i - 1]:.2f} + 2·({m:.3f}) = {ys[i]:.2f} °C. "
            "La recta no sigue la curva, y el error se acumula."
        )

    return _traza_cafe(
        "Euler: avanzar en línea recta con la pendiente del inicio (pasos de 2 min)",
        ts,
        ys,
        _pieza_recta,
        explicar,
    )


def _avanzar_lista(paso, h, n):
    ts, ys = [0.0], [90.0]
    for _ in range(n):
        ys.append(paso(_cafe, ts[-1], ys[-1], h))
        ts.append(ts[-1] + h)
    return ts, ys


def traza_u06_taylor():
    ts, ys = taylor2(_cafe, _cafe_curvatura, 0, 90, 2, 5)

    def pieza(t, y, h):
        ss = [h * k / 10 for k in range(1, 11)]
        return (
            [_r(t + s) for s in ss],
            [_r(y + s * _cafe(t, y) + s**2 / 2 * _cafe_curvatura(t, y)) for s in ss],
        )

    def explicar(i):
        y = ys[i - 1]
        return (
            f"Paso {i}: recta (pendiente {_cafe(0, y):.3f}) más curvatura "
            f"({_cafe_curvatura(0, y):.4f}): la pieza es una parábola que se dobla como la "
            f"curva real. T = {ys[i]:.2f} °C."
        )

    return _traza_cafe(
        "Taylor con 3 términos: recta + curvatura en cada paso", ts, ys, pieza, explicar
    )


def traza_u06_runge_kutta_2():
    ts, ys = heun(_cafe, 0, 90, 2, 5)

    def pieza(t, y, h):
        return [_r(t + h)], [_r(paso_heun(_cafe, t, y, h))]

    def explicar(i):
        t, y = ts[i - 1], ys[i - 1]
        k1 = _cafe(t, y)
        k2 = _cafe(t + 2, y + 2 * k1)
        return (
            f"Paso {i}: pendiente al inicio k1 = {k1:.3f}; un paso de prueba con k1 llega a "
            f"{y + 2 * k1:.2f} °C, donde la pendiente es k2 = {k2:.3f}. Con el promedio "
            f"{(k1 + k2) / 2:.3f}: T = {ys[i]:.2f} °C."
        )

    return _traza_cafe(
        "Runge-Kutta 2 (Heun): promedio de la pendiente al inicio y al final",
        ts,
        ys,
        pieza,
        explicar,
    )


def traza_u06_runge_kutta_4():
    ts, ys = rk4(_cafe, 0, 90, 2, 5)

    def pieza(t, y, h):
        return [_r(t + h)], [_r(paso_rk4(_cafe, t, y, h))]

    def ks(i):
        t, y, h = ts[i - 1], ys[i - 1], 2
        k1 = _cafe(t, y)
        k2 = _cafe(t + h / 2, y + h / 2 * k1)
        k3 = _cafe(t + h / 2, y + h / 2 * k2)
        k4 = _cafe(t + h, y + h * k3)
        return k1, k2, k3, k4

    def explicar(i):
        k1, k2, k3, k4 = ks(i)
        return (
            f"Paso {i}: cuatro pendientes, {k1:.3f}, {k2:.3f}, {k3:.3f} y {k4:.3f}, "
            f"promediadas con pesos 1, 2, 2, 1. T = {ys[i]:.4f} °C; la exacta es "
            f"{_cafe_exacto(ts[i]):.4f}."
        )

    return _traza_cafe(
        "Runge-Kutta 4: cuatro pendientes por paso (casi encima de la curva exacta)",
        ts,
        ys,
        pieza,
        explicar,
        columnas=["t (min)", "k1", "k2", "k3", "k4", "T", "Error"],
        fila=lambda i: [ts[i], *[_r(k) for k in ks(i)], _r(ys[i]), _r(ys[i] - _cafe_exacto(ts[i]))],
    )


def _sir(t, u):
    s, i = u
    return [-0.5 * s * i / 1000, 0.5 * s * i / 1000 - 0.2 * i]


def traza_u06_sistemas():
    _, finos = rk4_sistema(_sir, 0, [990, 10], 0.25, 160)
    dias_finos = [k * 0.25 for k in range(161)]
    ts, ys = rk4_sistema(_sir, 0, [990, 10], 1, 40)
    pasos = []
    for dia in [1, 10, 17, 20, 30, 40]:
        s, i = ys[dia]
        r = 1000 - s - i
        extra = " Es el pico de la epidemia." if dia == 17 else ""
        pasos.append(
            {
                "fila": [dia, _r(s), _r(i), _r(r)],
                "explicacion": (
                    f"Día {dia}: {s:.0f} sanos sin contagiar, {i:.0f} enfermos y {r:.0f} "
                    f"recuperados.{extra} Las dos cantidades avanzan JUNTAS: cada una usa la "
                    "otra para calcular su pendiente."
                ),
                "marcas": [
                    {"tipo": "linea_v", "x": dia},
                    _punto(dia, s, f"S = {s:.0f}"),
                    _punto(dia, i, f"I = {i:.0f}"),
                ],
            }
        )
    return {
        "titulo": "Modelo SIR con RK4: sanos (S) y enfermos (I) en un colegio de 1000",
        "ejes": {"x": [0, 40], "y": [-30, 1040]},
        "curvas": [
            {
                "etiqueta": "sanos sin contagiar (S)",
                "x": dias_finos,
                "y": [_r(u[0]) for u in finos],
            },
            {
                "etiqueta": "enfermos (I)",
                "x": dias_finos,
                "y": [_r(u[1]) for u in finos],
                "estilo": "referencia",
            },
        ],
        "columnas": ["Día", "Sanos (S)", "Enfermos (I)", "Recuperados"],
        "pasos": pasos,
    }


def traza_u06_segundo_orden():
    sistema = segundo_orden_a_sistema(lambda t, x, v: -4 * x - 0.4 * v)
    wd = 2 * math.sqrt(0.99)

    def exacta(t):
        return math.exp(-0.2 * t) * (math.cos(wd * t) + 0.2 / wd * math.sin(wd * t))

    ts, us = rk4_sistema(sistema, 0, [1, 0], 0.25, 40)
    xs_ref, ys_ref = _muestrear(exacta, 0, 10, 201)
    pasos = []
    for corte in [4, 8, 16, 24, 40]:
        t, (x, v) = ts[corte], us[corte]
        pasos.append(
            {
                "fila": [_r(t), _r(x), _r(v), _r(x - exacta(t))],
                "explicacion": (
                    f"t = {t:g} s ({corte} pasos de 0.25 s): posición {x:.4f} cm y velocidad "
                    f"{v:.4f} cm/s. RK4 avanza las dos juntas; la oscilación se apaga por el "
                    "amortiguador."
                ),
                "marcas": [
                    {
                        "tipo": "curva",
                        "x": [_r(z) for z in ts[: corte + 1]],
                        "y": [_r(u[0]) for u in us[: corte + 1]],
                    },
                    _punto(t, x, f"x = {x:.3f}"),
                ],
            }
        )
    return {
        "titulo": "Suspensión: x'' = −4x − 0.4x', resuelta como sistema con RK4 (h = 0.25 s)",
        "ejes": {"x": [0, 10], "y": [-0.75, 1.1]},
        "curvas": [
            {"etiqueta": "solución exacta", "x": xs_ref, "y": ys_ref, "estilo": "referencia"}
        ],
        "columnas": ["t (s)", "x (cm)", "v (cm/s)", "Error en x"],
        "pasos": pasos,
    }


def traza_u07_calor_explicito():
    u0, lam, pasos = [100, 25, 25, 25, 50], 0.25, 20
    xs = [0, 0.25, 0.5, 0.75, 1]
    perfiles = calor_explicito_tabla(u0, lam, pasos)
    final = [100, 87.5, 75, 62.5, 50]
    pasos_traza = []
    for j, u in enumerate(perfiles):
        interior = ", ".join(f"{t:.4g} °C" for t in u[1:-1])
        if j == 0:
            explicacion = (
                "Paso 0 (inicio): los extremos están a 100 °C y 50 °C; "
                "el interior de la barra está a 25 °C."
            )
        else:
            explicacion = (
                f"Paso {j}: cada punto interior se acerca al promedio de sus vecinos. "
                f"Temperaturas interiores: {interior}."
            )
        marcas = [{"tipo": "curva", "x": xs, "y": [_r(t) for t in u], "etiqueta": f"paso {j}"}]
        marcas += [{"tipo": "punto", "x": x, "y": _r(t)} for x, t in zip(xs, u, strict=True)]
        pasos_traza.append(
            {"fila": [j] + [_r(t) for t in u], "explicacion": explicacion, "marcas": marcas}
        )
    return {
        "titulo": "Temperatura a lo largo de la barra en cada paso de tiempo (λ = 0.25)",
        "ejes": {"x": [-0.04, 1.04], "y": [0, 110]},
        "curvas": [{"etiqueta": "estado final", "x": xs, "y": final, "estilo": "referencia"}],
        "columnas": ["Paso", "x = 0", "x = 0.25", "x = 0.5", "x = 0.75", "x = 1"],
        "pasos": pasos_traza,
    }


def traza_u07_calor_implicito():
    xs = [0, 0.25, 0.5, 0.75, 1]
    perfiles = calor_implicito_tabla([100, 25, 25, 25, 50], 1, 8)
    pasos = []
    for j, u in enumerate(perfiles):
        interior = ", ".join(f"{t:.4g} °C" for t in u[1:-1])
        explicacion = (
            "Paso 0 (inicio): extremos a 100 °C y 50 °C, interior a 25 °C. Usamos λ = 1, "
            "el doble del límite del método explícito."
            if j == 0
            else f"Paso {j}: se resuelve un sistema con las temperaturas NUEVAS de los vecinos. "
            f"Interior: {interior}. Sin oscilaciones, aunque λ = 1."
        )
        marcas = [{"tipo": "curva", "x": xs, "y": [_r(t) for t in u]}]
        marcas += [_punto(x, t) for x, t in zip(xs, u, strict=True)]
        pasos.append(
            {"fila": [j] + [_r(t) for t in u], "explicacion": explicacion, "marcas": marcas}
        )
    return {
        "titulo": "Calor con el método implícito y λ = 1 (el explícito explotaría)",
        "ejes": {"x": [-0.04, 1.04], "y": [0, 110]},
        "curvas": [
            {
                "etiqueta": "estado final",
                "x": xs,
                "y": [100, 87.5, 75, 62.5, 50],
                "estilo": "referencia",
            }
        ],
        "columnas": ["Paso", "x = 0", "x = 0.25", "x = 0.5", "x = 0.75", "x = 1"],
        "pasos": pasos,
    }


def _placa_u7():
    return placa_inicial(3, 100, 0, 75, 50)


def traza_u07_laplace_iterativo():
    final, cambios = laplace_gauss_seidel(_placa_u7(), 1e-4)
    alturas = [0, 1, 2, 3, 4]  # de abajo (0 °C) hacia arriba (100 °C), por la columna central

    def columna(malla):
        return [malla[4][2], malla[3][2], malla[2][2], malla[1][2], malla[0][2]]

    pasos = []
    for barrido in [1, 2, 3, 5, 10, len(cambios)]:
        malla, _ = _barridos(barrido)
        c = columna(malla)
        pasos.append(
            {
                "fila": [barrido, _r(c[3]), _r(c[2]), _r(c[1]), _r(cambios[barrido - 1])],
                "explicacion": (
                    f"Barrido {barrido}: cada punto interior pasó a ser el promedio de sus 4 "
                    f"vecinos. En la columna central: {c[3]:.2f}, {c[2]:.2f} y {c[1]:.2f} °C. "
                    f"Mayor cambio del barrido: {cambios[barrido - 1]:.4g} °C."
                    + (
                        " Ya cambia menos que la tolerancia (0.0001)."
                        if barrido == len(cambios)
                        else ""
                    )
                ),
                "marcas": [
                    {"tipo": "curva", "x": alturas, "y": [_r(t) for t in c]},
                    *[_punto(a, t) for a, t in zip(alturas, c, strict=True)],
                ],
            }
        )
    return {
        "titulo": "Liebmann: temperatura en la columna central de la placa, barrido a barrido",
        "ejes": {"x": [-0.15, 4.15], "y": [-5, 105]},
        "curvas": [
            {
                "etiqueta": "temperatura final",
                "x": alturas,
                "y": [_r(t) for t in columna(final)],
                "estilo": "referencia",
            }
        ],
        "columnas": ["Barrido", "Arriba", "Centro", "Abajo", "Mayor cambio"],
        "pasos": pasos,
    }


def _barridos(k):
    """La placa después de exactamente k barridos de Gauss-Seidel."""
    malla = _placa_u7()
    cambios = []
    for _ in range(k):
        malla, c = laplace_gauss_seidel(malla, tolerancia=math.inf)
        cambios += c
    return malla, cambios


def traza_u07_laplace_sistema():
    malla, _, b = laplace_sistema(_placa_u7())
    xs = [0, 1, 2, 3, 4]
    nombres = ["de arriba", "del medio", "de abajo"]
    pasos = []
    for i in range(1, 4):
        fila = malla[i]
        pasos.append(
            {
                "fila": [nombres[i - 1], *[_r(t) for t in fila[1:4]]],
                "explicacion": (
                    f"Fila {nombres[i - 1]}: {fila[1]:.2f}, {fila[2]:.2f} y {fila[3]:.2f} °C, "
                    "entre los bordes de 75 °C (izquierda) y 50 °C (derecha). Las 9 "
                    "temperaturas salieron JUNTAS de un solo sistema de 9 ecuaciones."
                ),
                "marcas": [
                    {"tipo": "curva", "x": xs, "y": [75, *[_r(t) for t in fila[1:4]], 50]},
                    *[_punto(x, t) for x, t in zip(xs[1:4], fila[1:4], strict=True)],
                ],
            }
        )
    return {
        "titulo": "Laplace como sistema: temperatura de cada fila de la placa",
        "ejes": {"x": [-0.15, 4.15], "y": [25, 90]},
        "curvas": [],
        "columnas": ["Fila", "Izquierda", "Centro", "Derecha"],
        "pasos": pasos,
    }


def traza_u07_onda():
    u0 = [min(i, 10 - i) / 10 for i in range(11)]
    formas = onda_explicita(u0, 1, 20)
    xs = [i / 10 for i in range(11)]
    pasos = []
    for k in [0, 1, 2, 3, 5, 7, 10, 15, 20]:
        u = formas[k]
        centro = u[5] + 0
        texto = {
            0: "La cuerda parte quieta, pulsada en el centro (forma de triángulo).",
            5: "A la cuarta parte del período, la cuerda pasa por la posición plana.",
            10: "A medio período, la forma aparece invertida.",
            7: "La cuerda sigue de largo: se arma la forma invertida.",
            15: "Tres cuartos del período: otra vez plana, ahora subiendo.",
            20: "Un período completo: la cuerda vuelve exactamente a la forma inicial.",
        }.get(k, "El pico se aplana y se reparte en dos ondas que viajan hacia los extremos.")
        pasos.append(
            {
                "fila": [k, _r(k * 0.1), _r(centro)],
                "explicacion": f"Paso {k} (t = {k * 0.1:g}): {texto}",
                "marcas": [
                    {"tipo": "curva", "x": xs, "y": [_r(y) + 0 for y in u]},
                    *[_punto(x, y + 0) for x, y in zip(xs, u, strict=True)],
                ],
            }
        )
    return {
        "titulo": "Cuerda que vibra: método explícito con r = 1 (extremos fijos)",
        "ejes": {"x": [-0.03, 1.03], "y": [-0.6, 0.6]},
        "curvas": [
            {"etiqueta": "forma inicial", "x": xs, "y": [_r(y) for y in u0], "estilo": "referencia"}
        ],
        "columnas": ["Paso", "t", "Altura en el centro"],
        "pasos": pasos,
    }


# --- Unidad 8: regresión ---------------------------------------------------------------

ESTUDIO = ([1, 2, 3, 4, 5, 6, 7], [0.5, 2.5, 2.0, 4.0, 3.5, 6.0, 5.5])
EJES_U8_RECTA = {"x": [0, 8], "y": [-1.6, 8.6]}


def _residuos(xs, ys, f):
    """Un segmento vertical por dato, del punto a la curva del modelo."""
    return [
        {"tipo": "curva", "x": [_r(x), _r(x)], "y": [_r(y), _r(f(x))]}
        for x, y in zip(xs, ys, strict=True)
    ]


def traza_u08_minimos_cuadrados():
    xs, ys = ESTUDIO
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    a0, a1 = regresion_lineal(xs, ys)
    pasos = [
        {
            "fila": ["solo datos", "—", "—"],
            "explicacion": (
                f"Los 7 datos y su punto promedio ({mx:g}, {my:.2f}). La mejor recta "
                "(línea punteada) siempre pasa por ese punto."
            ),
            "marcas": [*_puntos_datos(xs, ys), _punto(mx, my, "promedio")],
        }
    ]
    intentos = [
        (0, "Recta horizontal (pendiente 0): no sigue la subida de los datos."),
        (0.5, "Pendiente 0.5: mejor, pero los datos de la derecha quedan por encima."),
        (1.2, "Pendiente 1.2: se pasa; ahora los de la derecha quedan por debajo."),
        (a1, "Mínimos cuadrados: la pendiente que hace MÍNIMA la suma de cuadrados."),
    ]
    for m, texto in intentos:

        def f(x, m=m):
            return my + m * (x - mx)

        sr = suma_residuos(ys, [f(x) for x in xs])
        pasos.append(
            {
                "fila": [f"pendiente {m:.4g}", _r(m), _r(sr)],
                "explicacion": (
                    f"{texto} Las rayas verticales son los residuos (dato − recta); "
                    f"la suma de sus cuadrados es Sr = {sr:.2f}."
                ),
                "marcas": [
                    _curva_de(f, 0, 8, 2),
                    *_residuos(xs, ys, f),
                    *_puntos_datos(xs, ys),
                ],
            }
        )
    xr, yr = _muestrear(lambda x: a0 + a1 * x, 0, 8, 2)
    return {
        "titulo": "Mínimos cuadrados: la recta con la menor suma de residuos al cuadrado",
        "ejes": EJES_U8_RECTA,
        "curvas": [{"etiqueta": "mejor recta", "x": xr, "y": yr, "estilo": "referencia"}],
        "columnas": ["Recta", "Pendiente", "Sr"],
        "pasos": pasos,
    }


APP = ([0, 1, 2, 3, 4, 5], [3, 5, 9, 15, 27, 45])


def traza_u08_linealizacion():
    xs, ys = APP
    b0, b1 = regresion_lineal(xs, ys)
    a, b = ajuste_exponencial(xs, ys)
    sr_recta = suma_residuos(ys, [b0 + b1 * x for x in xs])
    sr_exp = suma_residuos(ys, [a * math.exp(b * x) for x in xs])
    mes6 = a * math.exp(b * 6)
    pasos = [
        {
            "fila": ["datos", "—", "—"],
            "explicacion": (
                "Usuarios (miles) en los primeros 6 meses. Cada mes crecen más que el anterior: "
                "la nube de puntos se curva hacia arriba."
            ),
            "marcas": _puntos_datos(xs, ys),
        },
        {
            "fila": ["recta", f"y = {b0:.2f} + {b1:.2f}x", _r(sr_recta)],
            "explicacion": (
                f"Una recta no sirve: en el mes 0 predice {b0:.2f} mil usuarios (¡negativo!) y "
                f"se aleja de los datos. Sr = {sr_recta:.1f}."
            ),
            "marcas": [
                _curva_de(lambda x: b0 + b1 * x, 0, 6, 2),
                *_residuos(xs, ys, lambda x: b0 + b1 * x),
                *_puntos_datos(xs, ys),
            ],
        },
        {
            "fila": ["exponencial", f"y = {a:.3f}·e^({b:.3f}x)", _r(sr_exp)],
            "explicacion": (
                f"Recta sobre (x, ln y) y luego se deshace el logaritmo: y = {a:.3f}·e^({b:.3f}x). "
                f"Pasa casi por todos los puntos: Sr = {sr_exp:.2f}."
            ),
            "marcas": [
                _curva_de(lambda x: a * math.exp(b * x), 0, 6),
                *_puntos_datos(xs, ys),
            ],
        },
        {
            "fila": ["predicción", "mes 6", _r(mes6)],
            "explicacion": (
                f"Con el modelo exponencial, en el mes 6 se esperan unos {mes6:.1f} mil usuarios."
            ),
            "marcas": [
                _curva_de(lambda x: a * math.exp(b * x), 0, 6),
                *_puntos_datos(xs, ys),
                _punto(6, mes6, f"mes 6: {mes6:.1f}"),
            ],
        },
    ]
    return {
        "titulo": "Linealización: un modelo exponencial ajustado con una recta sobre ln(y)",
        "ejes": {"x": [-0.3, 6.6], "y": [-8, 88]},
        "curvas": [],
        "columnas": ["Modelo", "Ecuación", "Sr"],
        "pasos": pasos,
    }


AUTO = ([0, 1, 2, 3, 4, 5], [2.1, 7.7, 13.6, 27.2, 40.9, 61.1])


def traza_u08_regresion_polinomial():
    xs, ys = AUTO
    pasos = []
    textos = {
        1: "La recta no puede seguir la curvatura: queda muy lejos al inicio y al final.",
        2: "La parábola sigue muy bien a los datos con solo 3 coeficientes.",
        3: "Grado 3 casi no mejora: el término x³ apenas vale 0.076.",
        5: "Grado 5 pasa por los 6 puntos (Sr = 0), pero entre ellos se tuerce y fuera de "
        "ellos se dispara: está copiando el ruido. Es el sobreajuste.",
    }
    for grado, texto in textos.items():
        coef = regresion_polinomial(xs, ys, grado)
        pred = [evaluar_polinomio(coef, x) for x in xs]
        sr = suma_residuos(ys, pred)
        sr = 0.0 if sr < 1e-9 else sr
        r2 = coeficiente_determinacion(ys, pred)
        fuera = evaluar_polinomio(coef, 5.5)
        pasos.append(
            {
                "fila": [grado, _r(sr), _r(r2), _r(fuera)],
                "explicacion": (
                    f"Grado {grado}: Sr = {sr:.2f}, r² = {r2:.4f}. {texto} "
                    f"En x = 5.5 predice {fuera:.1f} m."
                ),
                "marcas": [
                    _curva_de(lambda x, c=coef: evaluar_polinomio(c, x), 0, 5.5),
                    *_puntos_datos(xs, ys),
                    _punto(5.5, fuera, f"{fuera:.1f}"),
                ],
            }
        )
    return {
        "titulo": "Regresión polinomial: más grado no siempre es mejor",
        "ejes": {"x": [-0.3, 6], "y": [-8, 95]},
        "curvas": [],
        "columnas": ["Grado", "Sr", "r²", "y en x = 5.5"],
        "pasos": pasos,
    }


HELADOS = ([0, 2, 2.5, 1, 4, 7], [0, 1, 2, 3, 6, 2], [5, 10, 9, 0, 3, 27])


def traza_u08_regresion_multiple():
    x1, x2, y = HELADOS
    modelos = [
        (
            "solo temperatura",
            [x1],
            "Con una sola variable, varios puntos quedan lejos de la "
            "diagonal: la lluvia también importa.",
        ),
        (
            "solo lluvia",
            [x2],
            "La lluvia sola explica muy poco: los puntos quedan casi en una línea horizontal.",
        ),
        (
            "temperatura y lluvia",
            [x1, x2],
            "Con las dos variables a la vez, todos los puntos caen "
            "sobre la diagonal: el modelo y = 5 + 4·x1 − 3·x2 reproduce cada dato.",
        ),
    ]
    pasos = []
    for nombre, columnas, texto in modelos:
        coef = regresion_multiple(columnas, y)
        filas = list(zip(*columnas, strict=True))
        pred = [evaluar_multiple(coef, list(f)) for f in filas]
        r2 = coeficiente_determinacion(y, pred)
        pasos.append(
            {
                "fila": [nombre, _r(r2)],
                "explicacion": f"Modelo con {nombre}: r² = {r2:.3f}. {texto}",
                "marcas": [_punto(m, p) for m, p in zip(y, pred, strict=True)],
            }
        )
    diagonal = {"x": [-2, 29], "y": [-2, 29]}
    return {
        "titulo": "Regresión múltiple: ventas predichas (vertical) contra ventas medidas",
        "ejes": {"x": [-2, 29], "y": [-2, 29]},
        "curvas": [{"etiqueta": "predicción perfecta", **diagonal, "estilo": "referencia"}],
        "columnas": ["Variables del modelo", "r²"],
        "pasos": pasos,
    }


# Nombre de la traza (igual al archivo de python/examples sin .py) -> función que la genera.
TRAZAS = {
    "u00_python_minimo": traza_u00_python_minimo,
    "u00_numpy_minimo": traza_u00_numpy_minimo,
    "u00_funciones": traza_u00_funciones,
    "u00_derivada": traza_u00_derivada,
    "u00_integral": traza_u00_integral,
    "u00_matrices": traza_u00_matrices,
    "u00_notacion": traza_u00_notacion,
    "u01_error": traza_u01_error,
    "u01_punto_flotante": traza_u01_punto_flotante,
    "u01_tipos_de_error": traza_u01_tipos_de_error,
    "u01_taylor": traza_u01_taylor,
    "u02_biseccion": traza_u02_biseccion,
    "u02_falsa_posicion": traza_u02_falsa_posicion,
    "u02_punto_fijo": traza_u02_punto_fijo,
    "u02_newton_raphson": traza_u02_newton_raphson,
    "u02_secante": traza_u02_secante,
    "u03_gauss": traza_u03_gauss,
    "u03_gauss_jordan": traza_u03_gauss_jordan,
    "u03_lu": traza_u03_lu,
    "u03_condicion": traza_u03_condicion,
    "u03_jacobi": traza_u03_jacobi,
    "u03_gauss_seidel": traza_u03_gauss_seidel,
    "u04_vandermonde": traza_u04_vandermonde,
    "u04_diferencias_divididas": traza_u04_diferencias_divididas,
    "u04_lagrange": traza_u04_lagrange,
    "u04_trazador_lineal": traza_u04_trazador_lineal,
    "u04_trazador_cubico": traza_u04_trazador_cubico,
    "u04_parametrica": traza_u04_parametrica,
    "u05_trapecio": traza_u05_trapecio,
    "u05_simpson_13": traza_u05_simpson_13,
    "u05_simpson_38": traza_u05_simpson_38,
    "u05_cuadratura_gauss": traza_u05_cuadratura_gauss,
    "u05_integral_doble": traza_u05_integral_doble,
    "u05_diferenciacion": traza_u05_diferenciacion,
    "u06_euler": traza_u06_euler,
    "u06_taylor": traza_u06_taylor,
    "u06_runge_kutta_2": traza_u06_runge_kutta_2,
    "u06_runge_kutta_4": traza_u06_runge_kutta_4,
    "u06_sistemas": traza_u06_sistemas,
    "u06_segundo_orden": traza_u06_segundo_orden,
    "u07_calor_explicito": traza_u07_calor_explicito,
    "u07_calor_implicito": traza_u07_calor_implicito,
    "u07_laplace_iterativo": traza_u07_laplace_iterativo,
    "u07_laplace_sistema": traza_u07_laplace_sistema,
    "u07_onda": traza_u07_onda,
    "u08_minimos_cuadrados": traza_u08_minimos_cuadrados,
    "u08_linealizacion": traza_u08_linealizacion,
    "u08_regresion_polinomial": traza_u08_regresion_polinomial,
    "u08_regresion_multiple": traza_u08_regresion_multiple,
}


def a_json(traza):
    return json.dumps(traza, ensure_ascii=False, separators=(",", ":")) + "\n"


RAIZ = Path(__file__).resolve().parent.parent.parent
EJEMPLOS = RAIZ / "python" / "examples"
DATOS = RAIZ / "web" / "src" / "data"


def salida_de(ejemplo):
    """Ejecuta un ejemplo y devuelve lo que imprime."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        runpy.run_path(str(ejemplo), run_name="__main__")
    return buffer.getvalue()


def escribir_todas(datos=DATOS):
    datos = Path(datos)
    (datos / "trazas").mkdir(parents=True, exist_ok=True)
    (datos / "salidas").mkdir(parents=True, exist_ok=True)
    for nombre, generar in TRAZAS.items():
        (datos / "trazas" / f"{nombre}.json").write_text(a_json(generar()), encoding="utf-8")
        print(f"traza: {nombre}.json")
    for ejemplo in sorted(EJEMPLOS.glob("*.py")):
        archivo = datos / "salidas" / f"{ejemplo.stem}.txt"
        archivo.write_text(salida_de(ejemplo), encoding="utf-8")
        print(f"salida: {archivo.name}")


if __name__ == "__main__":
    escribir_todas(sys.argv[1] if len(sys.argv) > 1 else DATOS)
