import pytest

from matg.edp import (
    calor_explicito,
    calor_explicito_tabla,
    calor_implicito,
    calor_implicito_tabla,
    laplace_gauss_seidel,
    laplace_sistema,
    onda_explicita,
    placa_inicial,
)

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


def test_implicito_un_paso_resuelve_el_sistema_de_la_leccion():
    u1 = calor_implicito(U0, 0.25, 1)
    assert u1 == pytest.approx([100, 37.990196, 27.941176, 29.656863, 50])
    # cada ecuación: −λ·u[i−1] + (1 + 2λ)·u[i] − λ·u[i+1] = temperatura anterior
    for i in range(1, 4):
        assert -0.25 * u1[i - 1] + 1.5 * u1[i] - 0.25 * u1[i + 1] == pytest.approx(U0[i])


def test_implicito_es_estable_con_lambda_grande():
    assert max(calor_explicito(U0, 1, 5)) > 600  # el explícito explota
    for perfil in calor_implicito_tabla(U0, 1, 30):
        assert all(25 - 1e-9 <= t <= 100 + 1e-9 for t in perfil)
    assert calor_implicito(U0, 1, 200) == pytest.approx([100, 87.5, 75, 62.5, 50], abs=1e-6)
    with pytest.raises(ValueError):
        calor_implicito(U0, 0, 1)


CHAPRA = [[78.57, 76.12, 69.64], [63.17, 56.25, 52.46], [42.86, 33.26, 33.93]]


def test_laplace_iterativo_coincide_con_el_ejemplo_clasico():
    malla, cambios = laplace_gauss_seidel(placa_inicial(3, 100, 0, 75, 50), 1e-4)
    assert [fila[1:4] for fila in malla[1:4]] == [pytest.approx(f, abs=0.01) for f in CHAPRA]
    assert len(cambios) == 20
    assert cambios[0] == pytest.approx(46.484375)


def test_laplace_como_sistema():
    malla, A, b = laplace_sistema(placa_inicial(3, 100, 0, 75, 50))
    assert [fila[1:4] for fila in malla[1:4]] == [pytest.approx(f, abs=0.01) for f in CHAPRA]
    assert b == [175, 100, 150, 75, 0, 50, 75, 0, 50]
    assert A[4] == [0, -1, 0, -1, 4, -1, 0, -1, 0]  # el punto central tiene 4 vecinos interiores


def test_cada_punto_es_el_promedio_de_sus_vecinos():
    malla, _, _ = laplace_sistema(placa_inicial(4, 10, 20, 30, 40))
    for i in range(1, 5):
        for j in range(1, 5):
            vecinos = malla[i - 1][j] + malla[i + 1][j] + malla[i][j - 1] + malla[i][j + 1]
            assert malla[i][j] == pytest.approx(vecinos / 4)


def test_onda_con_r_igual_a_uno_vuelve_a_la_forma_inicial():
    u0 = [min(i, 10 - i) / 10 for i in range(11)]
    formas = onda_explicita(u0, 1, 20)
    assert formas[1][5] == pytest.approx(0.4)
    assert formas[10] == pytest.approx([-y for y in u0], abs=1e-12)
    assert formas[20] == pytest.approx(u0, abs=1e-12)


def test_onda_con_r_mayor_a_uno_es_inestable():
    u0 = [min(i, 10 - i) / 10 for i in range(11)]
    assert max(abs(y) for y in onda_explicita(u0, 1.2, 20)[-1]) > 1000
