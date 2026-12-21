import pytest

from matg.raices import biseccion, biseccion_tabla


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
