import math

import pytest

from matg.raices import (
    biseccion,
    biseccion_tabla,
    falsa_posicion,
    falsa_posicion_tabla,
    newton_raphson,
    newton_raphson_tabla,
    punto_fijo,
    punto_fijo_tabla,
    secante,
    secante_tabla,
)


def f(x):
    return x**3 + 4 * x**2 - 10


RAIZ = 1.3652300134


def test_biseccion_encuentra_la_raiz():
    assert biseccion(f, 1, 2, 1e-6) == pytest.approx(RAIZ, abs=1e-6)


def test_biseccion_tabla_coincide_con_la_leccion():
    _, iteraciones = biseccion_tabla(f, 1, 2, 1e-3)
    assert len(iteraciones) == 10  # la lección calcula n > 9.97
    assert iteraciones[0]["c"] == 1.5
    assert iteraciones[0]["fc"] == pytest.approx(2.375)
    assert iteraciones[1]["fc"] == pytest.approx(-1.796875)
    assert [it["tramo"] for it in iteraciones[:3]] == [0.5, 0.25, 0.125]  # como a mano


def test_biseccion_sin_cambio_de_signo_avisa():
    with pytest.raises(ValueError):
        biseccion_tabla(lambda x: x**2 + 1, -1, 1, 1e-3)


# ---------- Falsa posición, punto fijo, Newton-Raphson y secante ----------


def derivada(x):
    return 3 * x**2 + 8 * x


def g(x):
    return math.sqrt(10 / (4 + x))


def test_los_cuatro_metodos_encuentran_la_misma_raiz():
    assert falsa_posicion(f, 1, 2, 1e-9) == pytest.approx(RAIZ, abs=1e-8)
    assert punto_fijo(g, 1.5, 1e-9) == pytest.approx(RAIZ, abs=1e-8)
    assert newton_raphson(f, derivada, 2, 1e-9) == pytest.approx(RAIZ, abs=1e-8)
    assert secante(f, 1, 2, 1e-9) == pytest.approx(RAIZ, abs=1e-8)


def test_las_tablas_coinciden_con_las_versiones_minimas():
    assert falsa_posicion_tabla(f, 1, 2, 1e-3)[0] == falsa_posicion(f, 1, 2, 1e-3)
    assert punto_fijo_tabla(g, 1.5, 1e-3)[0] == punto_fijo(g, 1.5, 1e-3)
    assert newton_raphson_tabla(f, derivada, 2, 1e-3)[0] == newton_raphson(f, derivada, 2, 1e-3)
    assert secante_tabla(f, 1, 2, 1e-3)[0] == secante(f, 1, 2, 1e-3)


def test_falsa_posicion_coincide_con_la_leccion():
    _, it = falsa_posicion_tabla(f, 1, 2, 1e-3)
    assert len(it) == 6
    assert it[0]["c"] == pytest.approx(24 / 19)  # 2 - 14 * (1 - 2) / (-5 - 14)
    assert it[0]["fc"] == pytest.approx(-1.602274, abs=1e-6)
    assert all(fila["b"] == 2 for fila in it)  # el extremo derecho queda fijo


def test_newton_coincide_con_la_leccion():
    _, it = newton_raphson_tabla(f, derivada, 2, 1e-3)
    assert len(it) == 4
    assert it[0]["x_nuevo"] == 1.5  # 2 - 14 / 28
    assert it[1]["x_nuevo"] == pytest.approx(1.373333, abs=1e-6)


def test_secante_empieza_igual_que_falsa_posicion():
    _, sec = secante_tabla(f, 1, 2, 1e-3)
    _, fp = falsa_posicion_tabla(f, 1, 2, 1e-3)
    assert len(sec) == 5
    assert sec[0]["x2"] == pytest.approx(fp[0]["c"])
    assert sec[1]["x2"] == pytest.approx(fp[1]["c"])
    assert sec[2]["x2"] != pytest.approx(fp[2]["c"])  # aquí se separan


def test_punto_fijo_coincide_con_la_leccion():
    _, it = punto_fijo_tabla(g, 1.5, 1e-3)
    assert len(it) == 4
    assert it[0]["gx"] == pytest.approx(1.348400, abs=1e-6)


def test_punto_fijo_con_un_mal_despeje_diverge_y_avisa():
    def g_mala(x):
        return x - x**3 - 4 * x**2 + 10

    with pytest.raises((ArithmeticError, OverflowError)):
        punto_fijo_tabla(g_mala, 1.5, 1e-3, max_iteraciones=20)


def test_newton_con_tangente_horizontal_avisa():
    with pytest.raises(ZeroDivisionError):
        newton_raphson_tabla(lambda x: x**2 - 1, lambda x: 2 * x, 0, 1e-3)


def test_falsa_posicion_sin_cambio_de_signo_avisa():
    with pytest.raises(ValueError):
        falsa_posicion_tabla(lambda x: x**2 + 1, -1, 1, 1e-3)
