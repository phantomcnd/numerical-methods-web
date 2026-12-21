"""Unidad 3: sistemas de ecuaciones lineales A·x = b.

Las matrices son listas de filas (listas de Python), igual que en los ejemplos del sitio:
así cada operación se ve tal cual y no hace falta NumPy.
Ninguna función modifica las listas que recibe: trabaja sobre copias.
"""

CASI_CERO = 1e-12


def _copiar(A):
    return [list(fila) for fila in A]


def _identidad(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


# ---------- Eliminación de Gauss ----------


def gauss(A, b, pivoteo=True):
    """Resuelve A·x = b por eliminación de Gauss y sustitución hacia atrás.

    Con pivoteo=True (recomendado) usa pivoteo parcial: en cada columna sube la fila
    con el número más grande, para no dividir por cero ni por números muy pequeños.
    Devuelve (x, pasos), donde pasos describe cada operación de fila.
    """
    A, b = _copiar(A), list(b)
    n = len(b)
    pasos = []
    for k in range(n - 1):
        if pivoteo:
            mayor = max(range(k, n), key=lambda i: abs(A[i][k]))
            if mayor != k:
                A[k], A[mayor] = A[mayor], A[k]
                b[k], b[mayor] = b[mayor], b[k]
                pasos.append(
                    {"tipo": "intercambio", "filas": (k, mayor), "A": _copiar(A), "b": list(b)}
                )
        if abs(A[k][k]) < CASI_CERO:
            raise ZeroDivisionError(
                f"pivote cero en la columna {k + 1}: el sistema no tiene solución única"
            )
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] = A[i][j] - factor * A[k][j]
            b[i] = b[i] - factor * b[k]
            pasos.append(
                {
                    "tipo": "eliminar",
                    "fila": i,
                    "con": k,
                    "factor": factor,
                    "A": _copiar(A),
                    "b": list(b),
                }
            )
    if abs(A[n - 1][n - 1]) < CASI_CERO:
        raise ZeroDivisionError("el último pivote es cero: el sistema no tiene solución única")
    return sustitucion_atras(A, b), pasos


def sustitucion_atras(U, b):
    """Resuelve U·x = b cuando U es triangular superior (ceros debajo de la diagonal)."""
    n = len(b)
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        suma = sum(U[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - suma) / U[i][i]
    return x


def sustitucion_adelante(L, b):
    """Resuelve L·y = b cuando L es triangular inferior (ceros encima de la diagonal)."""
    n = len(b)
    y = [0.0] * n
    for i in range(n):
        suma = sum(L[i][j] * y[j] for j in range(i))
        y[i] = (b[i] - suma) / L[i][i]
    return y


def determinante(A):
    """Determinante con eliminación de Gauss: el producto de los pivotes.

    Cada intercambio de filas le cambia el signo.
    """
    U, signo = _copiar(A), 1
    n = len(U)
    for k in range(n):
        mayor = max(range(k, n), key=lambda i: abs(U[i][k]))
        if abs(U[mayor][k]) < CASI_CERO:
            return 0.0
        if mayor != k:
            U[k], U[mayor] = U[mayor], U[k]
            signo = -signo
        for i in range(k + 1, n):
            factor = U[i][k] / U[k][k]
            for j in range(k, n):
                U[i][j] = U[i][j] - factor * U[k][j]
    producto = signo
    for k in range(n):
        producto *= U[k][k]
    return producto


# ---------- Gauss-Jordan e inversa ----------


def gauss_jordan(A, b):
    """Resuelve A·x = b llevando A hasta la identidad. Devuelve (x, pasos)."""
    A, b = _copiar(A), list(b)
    n = len(b)
    pasos = []
    for k in range(n):
        mayor = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[mayor][k]) < CASI_CERO:
            raise ZeroDivisionError(
                f"pivote cero en la columna {k + 1}: el sistema no tiene solución única"
            )
        if mayor != k:
            A[k], A[mayor] = A[mayor], A[k]
            b[k], b[mayor] = b[mayor], b[k]
        pivote = A[k][k]
        A[k] = [v / pivote for v in A[k]]
        b[k] = b[k] / pivote
        pasos.append({"tipo": "normalizar", "fila": k, "A": _copiar(A), "b": list(b)})
        for i in range(n):
            if i != k:
                factor = A[i][k]
                A[i] = [A[i][j] - factor * A[k][j] for j in range(n)]
                b[i] = b[i] - factor * b[k]
                pasos.append(
                    {
                        "tipo": "eliminar",
                        "fila": i,
                        "con": k,
                        "factor": factor,
                        "A": _copiar(A),
                        "b": list(b),
                    }
                )
    return b, pasos


def inversa(A):
    """Matriz inversa con Gauss-Jordan: resuelve A·X = I, una columna de la identidad a la vez."""
    n = len(A)
    identidad = _identidad(n)
    columnas = [gauss_jordan(A, [identidad[i][j] for i in range(n)])[0] for j in range(n)]
    return [[columnas[j][i] for j in range(n)] for i in range(n)]


# ---------- Factorización LU ----------


def factorizar_lu(A):
    """A = L·U (Doolittle, sin pivoteo): L guarda los factores de Gauss y U el resultado."""
    U = _copiar(A)
    n = len(U)
    L = _identidad(n)
    for k in range(n - 1):
        if abs(U[k][k]) < CASI_CERO:
            raise ZeroDivisionError(
                f"pivote cero en la columna {k + 1}: hace falta pivoteo (P·A = L·U)"
            )
        for i in range(k + 1, n):
            factor = U[i][k] / U[k][k]
            L[i][k] = factor
            for j in range(k, n):
                U[i][j] = U[i][j] - factor * U[k][j]
    return L, U


def resolver_lu(L, U, b):
    """Con A = L·U, resolver A·x = b son dos sustituciones: L·y = b y luego U·x = y."""
    return sustitucion_atras(U, sustitucion_adelante(L, b))


# ---------- Normas y número de condición ----------


def norma_infinito(v_o_A):
    """Norma infinito: el mayor valor absoluto (vector) o la mayor suma de una fila (matriz)."""
    if isinstance(v_o_A[0], list):
        return max(sum(abs(v) for v in fila) for fila in v_o_A)
    return max(abs(v) for v in v_o_A)


def numero_condicion(A):
    """‖A‖·‖A⁻¹‖ con la norma infinito.

    Cerca de 1: sistema confiable. Muy grande: pequeños errores en los datos cambian mucho x.
    """
    return norma_infinito(A) * norma_infinito(inversa(A))


# ---------- Métodos iterativos ----------


def es_diagonal_dominante(A):
    """En cada fila, |diagonal| es mayor que la suma de |los demás elementos|."""
    return all(
        abs(fila[i]) > sum(abs(v) for j, v in enumerate(fila) if j != i) for i, fila in enumerate(A)
    )


def jacobi(A, b, x, tolerancia, max_iteraciones=100):
    """Jacobi: cada incógnita se despeja de su ecuación usando los valores de la iteración anterior.

    Devuelve (x, iteraciones); cada iteración guarda el vector y cuánto cambió (norma infinito).
    """
    x = list(x)
    n = len(b)
    iteraciones = []
    cambio = tolerancia + 1
    while cambio > tolerancia:
        if len(iteraciones) >= max_iteraciones:
            raise ArithmeticError(f"no converge en {max_iteraciones} iteraciones")
        nuevo = [
            (b[i] - sum(A[i][j] * x[j] for j in range(n) if j != i)) / A[i][i] for i in range(n)
        ]
        cambio = max(abs(nuevo[i] - x[i]) for i in range(n))
        x = nuevo
        iteraciones.append({"x": list(x), "cambio": cambio})
    return x, iteraciones


def gauss_seidel(A, b, x, tolerancia, max_iteraciones=100):
    """Gauss-Seidel: como Jacobi, pero cada valor nuevo se usa apenas se calcula.

    Devuelve (x, iteraciones). Cada iteración guarda también los valores intermedios
    (después de actualizar cada incógnita), para dibujar la "escalera".
    """
    x = list(x)
    n = len(b)
    iteraciones = []
    cambio = tolerancia + 1
    while cambio > tolerancia:
        if len(iteraciones) >= max_iteraciones:
            raise ArithmeticError(f"no converge en {max_iteraciones} iteraciones")
        cambio = 0.0
        intermedios = []
        for i in range(n):
            suma = sum(A[i][j] * x[j] for j in range(n) if j != i)
            nuevo = (b[i] - suma) / A[i][i]
            cambio = max(cambio, abs(nuevo - x[i]))
            x[i] = nuevo
            intermedios.append(list(x))
        iteraciones.append({"x": list(x), "cambio": cambio, "intermedios": intermedios})
    return x, iteraciones
