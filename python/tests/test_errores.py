import math

import pytest

from matg.errores import (
    a_binario,
    derivadas_cos,
    epsilon_maquina,
    error_absoluto,
    error_relativo,
    errores_derivada,
    polinomio_taylor,
    serie_exponencial,
    taylor_cos,
    tolerancia_cifras,
    valor_binario,
)


def test_mismo_error_absoluto_distinto_relativo():
    # puente de 10 000 cm medido como 9 999 y remache de 10 cm medido como 9
    assert error_absoluto(10000, 9999) == error_absoluto(10, 9) == 1
    assert error_relativo(10000, 9999) == pytest.approx(0.0001)
    assert error_relativo(10, 9) == pytest.approx(0.1)
    with pytest.raises(ValueError):
        error_relativo(0, 1)


def test_tolerancia_por_cifras_significativas():
    assert tolerancia_cifras(3) == pytest.approx(0.05)
    assert tolerancia_cifras(6) == pytest.approx(0.00005)


def test_serie_de_e_a_la_0_5_como_en_chapra():
    filas = serie_exponencial(0.5, 3)
    assert len(filas) == 6
    assert [round(f[1], 6) for f in filas] == [1, 1.5, 1.625, 1.645833, 1.648438, 1.648698]
    assert filas[0][3] is None
    assert filas[1][3] == pytest.approx(33.3333, 1e-4)
    assert filas[-1][3] < 0.05 <= filas[-2][3]
    # el error aproximado siempre es mayor que el verdadero en esta serie: es una cota segura
    assert all(f[3] > f[2] for f in filas[1:])


def test_0_1_no_tiene_binario_finito():
    assert a_binario(0.1, 12) == "0.000110011001"
    assert a_binario(0.5, 4) == "0.1000"
    assert valor_binario("0.000110011001") == pytest.approx(0.099853515625)
    assert 0.1 + 0.2 != 0.3
    with pytest.raises(ValueError):
        a_binario(1.5, 3)


def test_epsilon_de_maquina():
    eps = epsilon_maquina()
    assert eps == 2.0**-52
    assert 1.0 + eps != 1.0
    assert 1.0 + eps / 2 == 1.0


def test_el_error_de_la_derivada_baja_y_luego_sube():
    filas = errores_derivada(lambda x: x * x * x, 3, 1, range(1, 17))
    errores = [e for _, e in filas]
    mejor = errores.index(min(errores))
    assert 6 <= mejor <= 9  # el mejor h está cerca de 10⁻⁸ ≈ √ε
    assert errores[0] == pytest.approx(0.31)  # truncamiento: 3h + h²
    assert errores[-1] == 3  # con h = 10⁻¹⁶, 1 + h == 1 y la derivada sale 0


def test_taylor_de_cos():
    x = math.pi / 3
    assert taylor_cos(x, 1) == 1
    assert taylor_cos(x, 3) == pytest.approx(0.501796, abs=1e-6)
    errores = [abs(taylor_cos(x, n) - 0.5) for n in range(1, 7)]
    assert all(b < a for a, b in zip(errores, errores[1:], strict=False))
    assert taylor_cos(x, 10) == pytest.approx(0.5, abs=1e-14)


def test_polinomio_general_coincide_con_la_serie_de_cos():
    x = 0.7
    assert polinomio_taylor(derivadas_cos(0, 9), 0, x) == pytest.approx(taylor_cos(x, 5))
    # alrededor de otro punto también aproxima bien cerca de él
    assert polinomio_taylor(derivadas_cos(1, 8), 1, 1.2) == pytest.approx(math.cos(1.2), abs=1e-9)
