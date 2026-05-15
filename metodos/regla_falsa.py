def calcular(f, a, b, iteraciones=20):
    filas = []
    xr_anterior = None
    for i in range(1, iteraciones + 1):
        fa = f(a)
        fb = f(b)
        xr = (a * fb - b * fa) / (fb - fa)
        fxr = f(xr)
        tolerancia = 0 if xr_anterior is None else abs(xr - xr_anterior)
        filas.append([i, a, b, fa, fb, xr, fxr, tolerancia])
        if tolerancia < 1e-6 and i > 1:
            break
        if fa * fxr > 0:
            a = xr
        else:
            b = xr
        xr_anterior = xr
    return filas