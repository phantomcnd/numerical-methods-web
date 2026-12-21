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

from matg.edp import calor_explicito_tabla
from matg.raices import (
    biseccion_tabla,
    falsa_posicion_tabla,
    newton_raphson_tabla,
    punto_fijo_tabla,
    secante_tabla,
)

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


# Nombre de la traza (igual al archivo de python/examples sin .py) -> función que la genera.
TRAZAS = {
    "u02_biseccion": traza_u02_biseccion,
    "u02_falsa_posicion": traza_u02_falsa_posicion,
    "u02_punto_fijo": traza_u02_punto_fijo,
    "u02_newton_raphson": traza_u02_newton_raphson,
    "u02_secante": traza_u02_secante,
    "u07_calor_explicito": traza_u07_calor_explicito,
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
