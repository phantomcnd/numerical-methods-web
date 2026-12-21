import pytest

from matg.edp import calor_explicito, calor_explicito_tabla

U0 = [100, 25, 25, 25, 50]


def test_coincide_con_la_leccion_a_mano():
    assert calor_explicito(U0, 0.25, 1) == [100, 43.75, 25, 31.25, 50]
    assert calor_explicito(U0, 0.25, 2) == [100, 53.125, 31.25, 34.375, 50]


def test_llega_al_estado_final_lineal():
    final = calor_explicito(U0, 0.25, 200)
    assert final == pytest.approx([100, 87.5, 75, 62.5, 50], abs=1e-6)


def test_con_lambda_mayor_a_un_medio_es_inestable():
    # Con λ = 0.7 aparecen temperaturas imposibles (más de 100 °C), como explica la lección.
    assert max(calor_explicito(U0, 0.7, 5)) > 100


def test_tabla_incluye_el_paso_cero():
    perfiles = calor_explicito_tabla(U0, 0.25, 3)
    assert len(perfiles) == 4
    assert perfiles[0] == U0
    assert perfiles[3] == [100, 59.375, 37.5, 37.5, 50]
