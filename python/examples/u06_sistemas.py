# Sistema de EDO: una gripe en un colegio de 1000 estudiantes (modelo SIR)
#   S' = -β·S·I/N         (sanos que se contagian)
#   I' =  β·S·I/N - γ·I   (enfermos: entran contagiados, salen recuperados)
BETA, GAMMA, N = 0.5, 0.2, 1000


def f(t, u):
    sanos, enfermos = u
    contagios = BETA * sanos * enfermos / N
    return [-contagios, contagios - GAMMA * enfermos]


def mas(u, k, factor):  # u + factor·k, componente por componente
    return [a + factor * b for a, b in zip(u, k, strict=True)]


def rk4_sistema(f, t, u, h):  # paso 1: RK4 igual que antes, pero con listas
    k1 = f(t, u)
    k2 = f(t + h / 2, mas(u, k1, h / 2))
    k3 = f(t + h / 2, mas(u, k2, h / 2))
    k4 = f(t + h, mas(u, k3, h))
    return [u[i] + h * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6 for i in range(len(u))]


u = [990, 10]  # 990 sanos y 10 enfermos el día 0
for dia in range(1, 41):  # paso 2: repetir un paso por día
    u = rk4_sistema(f, dia - 1, u, 1)
    if dia % 10 == 0 or dia == 1:
        print(f"día {dia}: sanos sin contagiar = {u[0]:.1f}, enfermos = {u[1]:.1f}")
