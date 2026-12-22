import math

import pytest

from matg.interpolacion import (
    base_lagrange,
    coeficientes_newton,
    curva_parametrica,
    diferencias_divididas,
    evaluar_newton,
    evaluar_polinomio,
    evaluar_trazador,
    lagrange,
    matriz_vandermonde,
    punto_parametrico,
    trazador_cubico_natural,
    trazador_lineal,
    vandermonde,
)

XS, YS = [0, 1, 2, 3], [1, 3, 3, 7]  # p(x) = x³ − 4x² + 5x + 1


def p(x):
    return x**3 - 4 * x**2 + 5 * x + 1


def test_vandermonde_da_los_coeficientes_del_polinomio():
    assert matriz_vandermonde([2, 3]) == [[1, 2], [1, 3]]
    assert vandermonde(XS, YS) == pytest.approx([1, 5, -4, 1])
    assert evaluar_polinomio([1, 5, -4, 1], 1.5) == pytest.approx(p(1.5))


def test_tabla_de_diferencias_divididas():
    assert diferencias_divididas(XS, YS) == [[1, 3, 3, 7], [2, 0, 4], [-1, 2], [1]]
    assert coeficientes_newton(XS, YS) == [1, 2, -1, 1]


def test_newton_y_lagrange_coinciden_con_el_polinomio():
    coef = coeficientes_newton(XS, YS)
    for x in [-1, 0, 0.5, 1.5, 2.25, 3, 4]:
        assert evaluar_newton(XS, coef, x) == pytest.approx(p(x))
        assert lagrange(XS, YS, x) == pytest.approx(p(x))


def test_la_base_de_lagrange_es_un_interruptor():
    for i in range(len(XS)):
        for j, xj in enumerate(XS):
            assert base_lagrange(XS, i, xj) == pytest.approx(1 if i == j else 0)
    assert sum(base_lagrange(XS, i, 1.7) for i in range(len(XS))) == pytest.approx(1)


def test_newton_con_puntos_desordenados_y_no_equiespaciados():
    xs = [2.5, -1, 4, 0.5]
    ys = [math.sin(x) for x in xs]
    coef = coeficientes_newton(xs, ys)
    for x, y in zip(xs, ys, strict=True):
        assert evaluar_newton(xs, coef, x) == pytest.approx(y)
        assert lagrange(xs, ys, x) == pytest.approx(y)


def test_puntos_repetidos_o_listas_distintas_dan_error():
    with pytest.raises(ValueError, match="misma x"):
        lagrange([1, 1, 2], [0, 1, 2], 0.5)
    with pytest.raises(ValueError, match="misma cantidad"):
        diferencias_divididas([1, 2], [1])


def test_trazador_lineal():
    assert [trazador_lineal(XS, YS, x) for x in (0.5, 1.5, 2.5, 3)] == [2, 3, 5, 7]
    with pytest.raises(ValueError, match="fuera"):
        trazador_lineal(XS, YS, 3.5)


def test_trazador_cubico_natural():
    tramos = trazador_cubico_natural(XS, YS)
    assert [t[2] for t in tramos] == pytest.approx([0, -2.4, 3.6])
    for x, y in zip(XS, YS, strict=True):
        assert evaluar_trazador(XS, tramos, x) == pytest.approx(y)
    assert evaluar_trazador(XS, tramos, 1.5) == pytest.approx(2.85)


def test_trazador_cubico_es_suave_en_las_uniones():
    xs = [0, 0.5, 2, 3, 4.5]
    ys = [1, -1, 2, 0, 3]
    tramos = trazador_cubico_natural(xs, ys)
    for i in range(1, len(xs) - 1):
        a, b, c, d = tramos[i - 1]
        h = xs[i] - xs[i - 1]
        assert a + b * h + c * h**2 + d * h**3 == pytest.approx(ys[i])
        assert b + 2 * c * h + 3 * d * h**2 == pytest.approx(tramos[i][1])  # misma pendiente
        assert 2 * c + 6 * d * h == pytest.approx(2 * tramos[i][2])  # misma curvatura
    a, b, c, d = tramos[-1]
    h = xs[-1] - xs[-2]
    assert 2 * c + 6 * d * h == pytest.approx(0, abs=1e-12)  # natural en el extremo derecho


def test_trazador_cubico_vence_a_runge():
    def f(x):
        return 1 / (1 + 25 * x**2)

    xs = [-1 + 2 * i / 10 for i in range(11)]
    ys = [f(x) for x in xs]
    coef = coeficientes_newton(xs, ys)
    tramos = trazador_cubico_natural(xs, ys)
    muestras = [-1 + k / 500 for k in range(1001)]
    error_polinomio = max(abs(evaluar_newton(xs, coef, x) - f(x)) for x in muestras)
    error_trazador = max(abs(evaluar_trazador(xs, tramos, x) - f(x)) for x in muestras)
    assert error_polinomio > 1.9
    assert error_trazador < 0.025


def test_curva_parametrica_pasa_por_los_puntos_en_orden():
    puntos = [(0, 0), (2, 2), (0, 2), (2, 0)]
    for t, (x, y) in enumerate(puntos):
        assert punto_parametrico(puntos, t) == pytest.approx((x, y))
    assert punto_parametrico(puntos, 1.5) == pytest.approx((1, 2.25))
    xs, ys = curva_parametrica(puntos, 4)
    assert len(xs) == len(ys) == 13
