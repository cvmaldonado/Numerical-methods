def calcular(f, xi1, xi, iteraciones=20):
    filas = []
    xr_anterior = None
    for i in range(1, iteraciones + 1):
        fxi1 = f(xi1)
        fxi = f(xi)
        xr = xi - fxi * (xi1 - xi) / (fxi1 - fxi)
        tolerancia = 0 if xr_anterior is None else abs(xr - xr_anterior)
        filas.append([i, xi1, xi, fxi1, fxi, xr, tolerancia])
        if tolerancia < 1e-6 and i > 1:
            break
        xi1 = xi
        xi = xr
        xr_anterior = xr
    return filas