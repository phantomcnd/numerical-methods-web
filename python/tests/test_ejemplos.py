"""Reglas para los ejemplos que se muestran en el sitio."""

import runpy
from pathlib import Path

import pytest

EJEMPLOS = sorted((Path(__file__).parent.parent / "examples").glob("*.py"))
MAX_LINEAS_FUNCION = 15


@pytest.mark.parametrize("archivo", EJEMPLOS, ids=lambda p: p.name)
def test_el_ejemplo_se_ejecuta_sin_errores(archivo):
    runpy.run_path(str(archivo), run_name="__main__")


@pytest.mark.parametrize("archivo", EJEMPLOS, ids=lambda p: p.name)
def test_codigo_minimo_tiene_maximo_15_lineas(archivo):
    import ast

    arbol = ast.parse(archivo.read_text(encoding="utf-8"))
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.FunctionDef):
            lineas = nodo.end_lineno - nodo.lineno + 1
            assert lineas <= MAX_LINEAS_FUNCION, f"{nodo.name} tiene {lineas} líneas"
