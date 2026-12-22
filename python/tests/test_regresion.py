import math

import pytest

from matg.regresion import (
    ajuste_exponencial,
    ajuste_potencia,
    coeficiente_determinacion,
    ecuaciones_normales,
    evaluar_multiple,
    regresion_lineal,
    regresion_multiple,
    regresion_polinomial,
    suma_residuos,
)

ESTUDIO = ([1, 2, 3, 4, 5, 6, 7], [0.5, 2.5, 2.0, 4.0, 3.5, 6.0, 5.5])


def test_recta_del_ejemplo_clasico():
    a0, a1 = regresion_lineal(*ESTUDIO)
    assert a0 == pytest.approx(0.0714286)
    assert a1 == pytest.approx(0.8392857)


def test_la_recta_pasa_por_el_punto_promedio():
    xs, ys = ESTUDIO
    a0, a1 = regresion_lineal(xs, ys)
    assert a0 + a1 * (sum(xs) / len(xs)) == pytest.approx(sum(ys) / len(ys))


def test_es_la_recta_con_menor_suma_de_cuadrados():
    xs, ys = ESTUDIO
    a0, a1 = regresion_lineal(xs, ys)
    mejor = suma_residuos(ys, [a0 + a1 * x for x in xs])
    assert mejor == pytest.approx(2.9910714)
    for da0, da1 in [(0.1, 0), (-0.1, 0), (0, 0.05), (0, -0.05)]:
        otra = suma_residuos(ys, [a0 + da0 + (a1 + da1) * x for x in xs])
        assert otra > mejor


def test_r_cuadrado():
    xs, ys = ESTUDIO
    a0, a1 = regresion_lineal(xs, ys)
    assert coeficiente_determinacion(ys, [a0 + a1 * x for x in xs]) == pytest.approx(0.8683, 1e-4)
    assert coeficiente_determinacion([1, 2, 3], [1, 2, 3]) == 1


def test_datos_exactos_en_una_recta():
    assert regresion_lineal([0, 1, 2], [1, 3, 5]) == pytest.approx((1, 2))


def test_errores_de_la_recta():
    with pytest.raises(ValueError):
        regresion_lineal([1, 2], [1])
    with pytest.raises(ValueError):
        regresion_lineal([2, 2, 2], [1, 2, 3])
    with pytest.raises(ValueError):
        coeficiente_determinacion([4, 4], [4, 4])


def test_exponencial():
    a, b = ajuste_exponencial([0, 1, 2, 3, 4, 5], [3, 5, 9, 15, 27, 45])
    assert a == pytest.approx(2.9672, 1e-4)
    assert b == pytest.approx(0.5460, 1e-3)
    a, b = ajuste_exponencial([0, 1, 2], [2, 2 * math.e, 2 * math.e**2])
    assert (a, b) == pytest.approx((2, 1))
    with pytest.raises(ValueError):
        ajuste_exponencial([0, 1], [1, -1])


def test_potencia_ejemplo_de_chapra():
    a, b = ajuste_potencia([1, 2, 3, 4, 5], [0.5, 1.7, 3.4, 5.7, 8.4])
    assert a == pytest.approx(0.5009, 1e-3)
    assert b == pytest.approx(1.7517, 1e-3)
    with pytest.raises(ValueError):
        ajuste_potencia([0, 1], [1, 2])


AUTO = ([0, 1, 2, 3, 4, 5], [2.1, 7.7, 13.6, 27.2, 40.9, 61.1])


def test_parabola_ejemplo_de_chapra():
    coef = regresion_polinomial(*AUTO, 2)
    assert coef == pytest.approx([2.47857, 2.35929, 1.86071], abs=1e-5)


def test_ecuaciones_normales_de_la_parabola():
    xs, ys = AUTO
    A, b = ecuaciones_normales([xs, [x * x for x in xs]], ys)
    assert A == [[6, 15, 55], [15, 55, 225], [55, 225, 979]]
    assert b == pytest.approx([152.6, 585.6, 2488.8])


def test_grado_1_coincide_con_la_recta():
    assert regresion_polinomial(*ESTUDIO, 1) == pytest.approx(list(regresion_lineal(*ESTUDIO)))


def test_grado_n_menos_1_interpola():
    xs, ys = AUTO
    coef = regresion_polinomial(xs, ys, 5)
    pred = [sum(c * x**k for k, c in enumerate(coef)) for x in xs]
    assert suma_residuos(ys, pred) == pytest.approx(0, abs=1e-8)
    with pytest.raises(ValueError):
        regresion_polinomial(xs, ys, 6)


def test_multiple_ejemplo_de_chapra():
    x1, x2, y = [0, 2, 2.5, 1, 4, 7], [0, 1, 2, 3, 6, 2], [5, 10, 9, 0, 3, 27]
    coef = regresion_multiple([x1, x2], y)
    assert coef == pytest.approx([5, 4, -3])
    assert evaluar_multiple(coef, [5, 1]) == pytest.approx(22)
