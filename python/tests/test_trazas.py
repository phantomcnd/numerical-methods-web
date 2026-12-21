"""Las trazas publicadas en el sitio deben coincidir con lo que genera Python."""

from pathlib import Path

import pytest

from matg.trazas import TRAZAS, a_json, salida_de

DESTINO = Path(__file__).parent.parent.parent / "web" / "src" / "data" / "trazas"
EJEMPLOS = Path(__file__).parent.parent / "examples"


@pytest.mark.parametrize("nombre", TRAZAS)
def test_la_traza_publicada_esta_actualizada(nombre):
    archivo = DESTINO / f"{nombre}.json"
    assert archivo.exists(), f"Falta {archivo}. Ejecuta: python -m matg.trazas"
    assert archivo.read_text(encoding="utf-8") == a_json(TRAZAS[nombre]()), (
        f"{archivo.name} está desactualizada. Ejecuta: python -m matg.trazas"
    )


@pytest.mark.parametrize("nombre", TRAZAS)
def test_cada_traza_tiene_su_ejemplo(nombre):
    assert (EJEMPLOS / f"{nombre}.py").exists()


def test_formato_de_la_traza_de_biseccion():
    traza = TRAZAS["u02_biseccion"]()
    assert len(traza["pasos"]) == 10
    assert all(len(p["fila"]) == len(traza["columnas"]) for p in traza["pasos"])
    tipos = {m["tipo"] for p in traza["pasos"] for m in p["marcas"]}
    assert tipos <= {"intervalo", "linea_v", "punto", "curva"}


@pytest.mark.parametrize("ejemplo", sorted(EJEMPLOS.glob("*.py")), ids=lambda p: p.name)
def test_la_salida_publicada_esta_actualizada(ejemplo):
    archivo = DESTINO.parent / "salidas" / f"{ejemplo.stem}.txt"
    assert archivo.exists(), f"Falta {archivo}. Ejecuta: python -m matg.trazas"
    assert archivo.read_text(encoding="utf-8") == salida_de(ejemplo), (
        f"{archivo.name} está desactualizada. Ejecuta: python -m matg.trazas"
    )


@pytest.mark.parametrize("nombre", TRAZAS)
def test_formato_de_todas_las_trazas(nombre):
    traza = TRAZAS[nombre]()
    assert traza["pasos"], "la traza no tiene pasos"
    assert all(len(p["fila"]) == len(traza["columnas"]) for p in traza["pasos"])
    assert all(p["explicacion"] for p in traza["pasos"])
    tipos = {m["tipo"] for p in traza["pasos"] for m in p["marcas"]}
    assert tipos <= {"intervalo", "linea_v", "punto", "curva"}
    (x_min, x_max), (y_min, y_max) = traza["ejes"]["x"], traza["ejes"]["y"]
    assert x_min < x_max and y_min < y_max
