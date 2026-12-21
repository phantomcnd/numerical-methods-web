import pytest

from matg.sistemas import (
    determinante,
    es_diagonal_dominante,
    factorizar_lu,
    gauss,
    gauss_jordan,
    gauss_seidel,
    inversa,
    jacobi,
    numero_condicion,
    resolver_lu,
)

A = [[4, -2, 1], [-2, 5, -2], [1, -2, 4]]
B = [11, -18, 17]
SOLUCION = [1, -2, 3]


def cerca(v, w, tol=1e-9):
    return all(abs(a - b) <= tol for a, b in zip(v, w, strict=True))


def test_los_metodos_directos_dan_la_solucion():
    assert cerca(gauss(A, B)[0], SOLUCION)
    assert cerca(gauss(A, B, pivoteo=False)[0], SOLUCION)
    assert cerca(gauss_jordan(A, B)[0], SOLUCION)
    L, U = factorizar_lu(A)
    assert cerca(resolver_lu(L, U, B), SOLUCION)


def test_no_modifica_los_datos_de_entrada():
    copia_A, copia_B = [list(f) for f in A], list(B)
    gauss(A, B)
    gauss_jordan(A, B)
    factorizar_lu(A)
    assert A == copia_A and B == copia_B


def test_gauss_coincide_con_la_leccion():
    _, pasos = gauss(A, B, pivoteo=False)
    assert [p["factor"] for p in pasos] == [-0.5, 0.25, -0.375]
    assert pasos[-1]["A"][2][2] == pytest.approx(3.1875)
    assert pasos[-1]["b"] == pytest.approx([11, -12.5, 9.5625])


def test_lu_guarda_los_factores_de_gauss():
    L, U = factorizar_lu(A)
    assert L == [[1, 0, 0], [-0.5, 1, 0], [0.25, -0.375, 1]]
    assert U[2][2] == pytest.approx(3.1875)
    # L·U reconstruye A
    producto = [[sum(L[i][k] * U[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    assert all(cerca(producto[i], A[i]) for i in range(3))


def test_determinante_es_el_producto_de_los_pivotes():
    assert determinante(A) == pytest.approx(4 * 4 * 3.1875)  # 51
    assert determinante([[0, 1], [1, 0]]) == pytest.approx(-1)  # un intercambio cambia el signo
    assert determinante([[1, 2], [2, 4]]) == 0


def test_inversa_por_la_matriz_da_la_identidad():
    inv = inversa(A)
    producto = [[sum(A[i][k] * inv[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    identidad = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert all(cerca(producto[i], identidad[i]) for i in range(3))


def test_pivoteo_evita_dividir_por_cero():
    M, v = [[0, 1], [1, 1]], [1, 2]  # sin pivoteo, el primer pivote es 0
    assert cerca(gauss(M, v)[0], [1, 1])
    with pytest.raises(ZeroDivisionError):
        gauss(M, v, pivoteo=False)


def test_sistema_sin_solucion_unica_avisa():
    with pytest.raises(ZeroDivisionError):
        gauss([[1, 2], [2, 4]], [3, 6])


def test_numero_de_condicion():
    assert numero_condicion(A) == pytest.approx(81 / 17)  # ≈ 4.76: confiable
    assert numero_condicion([[1, 1], [1, 1.01]]) == pytest.approx(404.01)


def test_iterativos_convergen_y_gauss_seidel_es_mas_rapido():
    assert es_diagonal_dominante(A)
    xj, itj = jacobi(A, B, [0, 0, 0], 1e-3)
    xg, itg = gauss_seidel(A, B, [0, 0, 0], 1e-3)
    assert cerca(xj, SOLUCION, 1e-2) and cerca(xg, SOLUCION, 1e-2)
    assert (len(itj), len(itg)) == (33, 8)
    assert itj[0]["x"] == [2.75, -3.6, 4.25]
    assert itg[0]["x"] == pytest.approx([2.75, -2.5, 2.3125])


def test_jacobi_sin_diagonal_dominante_puede_diverger():
    M, v = [[1, 3], [2, 1]], [4, 3]  # solución (1, 1), pero la diagonal es chica
    assert not es_diagonal_dominante(M)
    with pytest.raises(ArithmeticError):
        jacobi(M, v, [0, 0], 1e-3, max_iteraciones=50)
