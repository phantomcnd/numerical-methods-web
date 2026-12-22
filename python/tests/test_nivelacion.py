import pytest

from matg.nivelacion import (
    cambios_de_signo,
    diferencias,
    multiplicar,
    pendiente_secante,
    resolver_2x2,
    suma_rectangulos,
    sumatoria,
    tabla_valores,
)


def test_tabla_y_raices_de_x_cuadrado_menos_4():
    tabla = tabla_valores(lambda x: x * x - 4, range(-3, 4))
    xs, ys = zip(*tabla, strict=True)
    assert ys == (5, 0, -3, -4, -3, 0, 5)
    assert cambios_de_signo(xs, ys) == [(-2, -2), (2, 2)]


def test_cambio_de_signo_entre_dos_puntos():
    assert cambios_de_signo([0, 1, 2], [-1, -0.5, 3]) == [(1, 2)]


def test_la_secante_se_acerca_a_la_derivada():
    def f(x):
        return x * x

    pendientes = [pendiente_secante(f, 1, h) for h in [1, 0.5, 0.1, 0.01]]
    assert pendientes == pytest.approx([3, 2.5, 2.1, 2.01])
    with pytest.raises(ValueError):
        pendiente_secante(f, 1, 0)


def test_rectangulos_se_acercan_al_area():
    def f(x):
        return x * x

    assert suma_rectangulos(f, 0, 2, 2) == pytest.approx(1)
    assert suma_rectangulos(f, 0, 2, 4) == pytest.approx(1.75)
    assert suma_rectangulos(f, 0, 2, 1000) == pytest.approx(8 / 3, abs=0.005)
    # con la altura en el medio el error es mucho menor
    assert suma_rectangulos(f, 0, 2, 4, "medio") == pytest.approx(2.625)
    with pytest.raises(ValueError):
        suma_rectangulos(f, 0, 2, 0)


def test_sistema_del_cine():
    A, b = [[2, 1], [1, 2]], [25, 20]
    x = resolver_2x2(A, b)
    assert x == pytest.approx([10, 5])
    assert multiplicar(A, x) == pytest.approx(b)
    with pytest.raises(ValueError):
        resolver_2x2([[1, 2], [2, 4]], [3, 6])


def test_notacion():
    assert diferencias([18, 21, 19, 24, 22]) == [3, -2, 5, -2]
    assert sumatoria(lambda i: i * i, 1, 5) == 55
    assert sumatoria(lambda i: i, 1, 100) == 5050
