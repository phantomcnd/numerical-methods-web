import math

import pytest

from matg.integracion import (
    cuadratura_gauss,
    derivada_datos,
    diferencia_adelante,
    diferencia_atras,
    diferencia_central,
    integral_doble_trapecio,
    simpson_13,
    simpson_38,
    trapecio,
    trapecio_datos,
)


def potencia(t):
    return math.sin(math.pi * t / 12)


EXACTA = 24 / math.pi


def test_trapecio_con_los_numeros_de_la_leccion():
    assert trapecio(potencia, 0, 12, 6) == pytest.approx(7.464101615)
    assert trapecio(potencia, 0, 12, 1) == pytest.approx(0, abs=1e-12)


def test_trapecio_es_exacto_para_rectas_y_su_error_baja_a_la_cuarta_parte():
    assert trapecio(lambda x: 3 * x + 1, 0, 2, 1) == pytest.approx(8)
    e6 = trapecio(potencia, 0, 12, 6) - EXACTA
    e12 = trapecio(potencia, 0, 12, 12) - EXACTA
    assert e6 / e12 == pytest.approx(4, rel=0.02)


def test_trapecio_con_datos_de_anchos_distintos():
    xs = [0, 1, 3, 4]
    ys = [0, 2, 2, 0]
    assert trapecio_datos(xs, ys) == pytest.approx(1 + 4 + 1)
    with pytest.raises(ValueError, match="ordenadas"):
        trapecio_datos([0, 2, 1], [0, 0, 0])


def test_simpson_13():
    assert simpson_13(potencia, 0, 12, 6) == pytest.approx(7.642734410)
    assert simpson_13(lambda x: x**3, 0, 2, 2) == pytest.approx(4)  # exacto hasta grado 3
    e6 = simpson_13(potencia, 0, 12, 6) - EXACTA
    e12 = simpson_13(potencia, 0, 12, 12) - EXACTA
    assert e6 / e12 == pytest.approx(16, rel=0.05)
    with pytest.raises(ValueError, match="múltiplo de 2"):
        simpson_13(potencia, 0, 12, 3)


def test_simpson_38():
    assert simpson_38(potencia, 0, 12, 6) == pytest.approx(7.647114317)
    assert simpson_38(lambda x: x**3 - x, 0, 3, 3) == pytest.approx(81 / 4 - 9 / 2)
    with pytest.raises(ValueError, match="múltiplo de 3"):
        simpson_38(potencia, 0, 12, 4)


def test_cuadratura_de_gauss():
    assert cuadratura_gauss(potencia, 0, 12, 2) == pytest.approx(7.394286102)
    assert cuadratura_gauss(potencia, 0, 12, 3) == pytest.approx(7.644742528)
    # Con k puntos es exacta para polinomios de grado 2k − 1.
    for k in (1, 2, 3, 4):
        grado = 2 * k - 1
        assert cuadratura_gauss(lambda x, g=grado: x**g + 1, 0, 2, k) == pytest.approx(
            2 ** (grado + 1) / (grado + 1) + 2
        )
    with pytest.raises(ValueError, match="puntos"):
        cuadratura_gauss(potencia, 0, 12, 7)


def test_integral_doble():
    def loma(x, y):
        return math.exp(-(x * x + y * y))

    assert integral_doble_trapecio(loma, 0, 1, 0, 1, 2, 2) == pytest.approx(0.534902445)
    exacta = (math.sqrt(math.pi) / 2 * math.erf(1)) ** 2
    assert integral_doble_trapecio(loma, 0, 1, 0, 1, 16, 16) == pytest.approx(exacta, abs=4e-4)
    assert integral_doble_trapecio(lambda x, y: x + y, 0, 2, 0, 3, 1, 1) == pytest.approx(15)


def test_diferencias_finitas():
    assert diferencia_adelante(potencia, 4, 2) == pytest.approx(0.0669873)
    assert diferencia_atras(potencia, 4, 2) == pytest.approx(0.1830127)
    assert diferencia_central(potencia, 4, 2) == pytest.approx(0.125)
    exacta = math.pi / 12 * math.cos(math.pi / 3)
    error_central = abs(diferencia_central(potencia, 4, 0.1) - exacta)
    error_adelante = abs(diferencia_adelante(potencia, 4, 0.1) - exacta)
    assert error_central < error_adelante / 100


def test_h_demasiado_pequeno_aumenta_el_error_por_redondeo():
    exacta = math.pi / 12 * math.cos(math.pi / 3)
    bueno = abs(diferencia_central(potencia, 4, 1e-4) - exacta)
    malo = abs(diferencia_central(potencia, 4, 1e-12) - exacta)
    assert malo > 1000 * bueno


def test_derivada_de_una_tabla():
    xs = list(range(0, 13, 2))
    d = derivada_datos(xs, [potencia(t) for t in xs])
    assert d[2] == pytest.approx(0.125)
    assert d[3] == pytest.approx(0, abs=1e-12)
    assert derivada_datos([0, 1, 2], [0, 1, 4]) == pytest.approx([0, 2, 4])  # exacta para x²
    with pytest.raises(ValueError, match="igualmente espaciadas"):
        derivada_datos([0, 1, 3], [0, 1, 9])
