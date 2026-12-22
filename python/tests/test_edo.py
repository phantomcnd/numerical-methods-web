import math

import pytest

from matg.edo import (
    euler,
    euler_sistema,
    heun,
    rk4,
    rk4_sistema,
    segundo_orden_a_sistema,
    taylor2,
)


def cafe(t, temperatura):
    return -0.1 * (temperatura - 20)


def exacta(t):
    return 20 + 70 * math.exp(-0.1 * t)


def test_euler_con_los_numeros_de_la_leccion():
    ts, ys = euler(cafe, 0, 90, 2, 5)
    assert ts == [0, 2, 4, 6, 8, 10]
    assert ys == pytest.approx([90, 76, 64.8, 55.84, 48.672, 42.9376])


def test_taylor_y_heun_coinciden_en_una_ecuacion_lineal():
    _, yt = taylor2(cafe, lambda t, y: 0.01 * (y - 20), 0, 90, 2, 5)
    _, yh = heun(cafe, 0, 90, 2, 5)
    assert yt == pytest.approx(yh)
    assert yh[1] == pytest.approx(77.4)


def test_rk4_es_casi_exacto():
    ts, ys = rk4(cafe, 0, 90, 2, 5)
    assert ys[1] == pytest.approx(77.311333, abs=1e-6)
    assert max(abs(y - exacta(t)) for t, y in zip(ts, ys, strict=True)) < 5e-4


@pytest.mark.parametrize(("metodo", "orden"), [(euler, 1), (heun, 2), (rk4, 4)])
def test_orden_de_cada_metodo(metodo, orden):
    """Si h se divide por 2, el error se divide por 2 elevado al orden."""
    error_grueso = abs(metodo(cafe, 0, 90, 1, 10)[1][-1] - exacta(10))
    error_fino = abs(metodo(cafe, 0, 90, 0.5, 20)[1][-1] - exacta(10))
    assert error_grueso / error_fino == pytest.approx(2**orden, rel=0.1)


def test_euler_con_paso_demasiado_grande_es_inestable():
    _, ys = euler(cafe, 0, 90, 25, 4)
    assert ys[1] == pytest.approx(-85)
    assert abs(ys[-1] - 20) > abs(ys[0] - 20)  # se aleja en vez de acercarse a 20 °C


def test_sistema_sir():
    def sir(t, u):
        s, i = u
        return [-0.5 * s * i / 1000, 0.5 * s * i / 1000 - 0.2 * i]

    ts, ys = rk4_sistema(sir, 0, [990, 10], 1, 40)
    assert ys[1] == pytest.approx([984.2622, 13.4127], abs=1e-4)
    pico = max(range(len(ys)), key=lambda k: ys[k][1])
    assert ts[pico] == 17
    assert all(s + i <= 1000 + 1e-9 for s, i in ys)


def test_segundo_orden_como_sistema():
    sistema = segundo_orden_a_sistema(lambda t, x, v: -4 * x - 0.4 * v)
    assert sistema(0, [1, 0]) == [0, -4]
    _, us = rk4_sistema(sistema, 0, [1, 0], 0.25, 1)
    assert us[1] == pytest.approx([0.8816667, -0.9120417], abs=1e-7)

    wd = 2 * math.sqrt(0.99)
    exacta_x = math.exp(-2) * (math.cos(wd * 10) + 0.2 / wd * math.sin(wd * 10))
    _, us = rk4_sistema(sistema, 0, [1, 0], 0.1, 100)
    assert us[-1][0] == pytest.approx(exacta_x, abs=1e-4)
    _, ue = euler_sistema(sistema, 0, [1, 0], 0.25, 40)
    assert abs(ue[-1][0]) > 10  # Euler hace crecer la oscilación


def test_argumentos_invalidos():
    with pytest.raises(ValueError):
        euler(cafe, 0, 90, -1, 5)
    with pytest.raises(ValueError):
        rk4(cafe, 0, 90, 1, 0)
