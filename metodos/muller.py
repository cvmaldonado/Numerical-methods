def calcular(f, x0, x1, x2, iteraciones=20):
    filas = []
    for i in range(1, iteraciones + 1):
        f0, f1, f2 = f(x0), f(x1), f(x2)
        h0 = x1 - x0
        h1 = x2 - x1
        d0 = (f1 - f0) / h0
        d1 = (f2 - f1) / h1
        a = (d1 - d0) / (h1 + h0)
        b = a * h1 + d1
        c = f2
        discriminante = b**2 - 4*a*c
        if discriminante < 0:
            raiz_disc = (-discriminante)**0.5
        else:
            raiz_disc = discriminante**0.5
        if abs(b + raiz_disc) > abs(b - raiz_disc):
            x3 = x2 - (2*c) / (b + raiz_disc)
        else:
            x3 = x2 - (2*c) / (b - raiz_disc)
        error = abs(x3 - x2)
        filas.append([i, x0, x1, x2, f0, f1, f2, h0, h1, d0, d1, a, b, c, x3, error])
        if error < 1e-6 and i > 1:
            break
        x0, x1, x2 = x1, x2, x3
    return filas