def calcular(f, df, ddf, x0, iteraciones=20):
    filas = []
    xi = x0
    xr_anterior = None
    for i in range(1, iteraciones + 1):
        fxi = f(xi)
        dfxi = df(xi)
        ddfxi = ddf(xi)
        denom = dfxi**2 - fxi * ddfxi
        xr = xi - (fxi * dfxi) / denom
        tolerancia = 0 if xr_anterior is None else abs(xr - xr_anterior)
        filas.append([i, xi, fxi, dfxi, ddfxi, xr, tolerancia])
        if tolerancia < 1e-6 and i > 1:
            break
        xi = xr
        xr_anterior = xr
    return filas