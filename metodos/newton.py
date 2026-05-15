def calcular(f, df, x0, iteraciones=20):
    filas = []
    xi = x0
    xr_anterior = None
    for i in range(1, iteraciones + 1):
        fxi = f(xi)
        dfxi = df(xi)
        xr = xi - fxi / dfxi
        tolerancia = 0 if xr_anterior is None else abs(xr - xr_anterior)
        filas.append([i, xi, fxi, dfxi, xr, tolerancia])
        if tolerancia < 1e-6 and i > 1:
            break
        xi = xr
        xr_anterior = xr
    return filas