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
import runpy
import sys
from pathlib import Path

from matg.edp import calor_explicito_tabla
from matg.raices import biseccion_tabla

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
