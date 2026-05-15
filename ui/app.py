import customtkinter as ctk
import sympy as sp
from ui.metodo_frame import MetodoFrame
from metodos import biseccion, regla_falsa, newton, secante, raices_multiples, muller

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

x = sp.Symbol('x')

def parsear(expr_str):
    return sp.lambdify(x, sp.sympify(expr_str), "math")

def parsear_derivada(expr_str):
    expr = sp.sympify(expr_str)
    return sp.lambdify(x, sp.diff(expr, x), "math")

def parsear_segunda_derivada(expr_str):
    expr = sp.sympify(expr_str)
    return sp.lambdify(x, sp.diff(expr, x, 2), "math")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Métodos Numéricos")
        self.geometry("1100x680")

        tabs = ctk.CTkTabview(self)
        tabs.pack(fill="both", expand=True, padx=12, pady=12)

        # ── Bisección ──────────────────────────────────────
        tabs.add("Bisección")
        MetodoFrame(
            tabs.tab("Bisección"),
            titulo="Método de Bisección",
            campos=[("f(x)", "fx"), ("a", "a"), ("b", "b")],
            columnas=["i", "a", "b", "f(a)", "f(b)", "xr", "f(xr)", "tolerancia"],
            calcular_fn=lambda v: biseccion.calcular(
                parsear(v["fx"]), float(v["a"]), float(v["b"])
            )
        ).pack(fill="both", expand=True)

        # ── Regla Falsa ────────────────────────────────────
        tabs.add("Regla Falsa")
        MetodoFrame(
            tabs.tab("Regla Falsa"),
            titulo="Método de Regla Falsa",
            campos=[("f(x)", "fx"), ("a", "a"), ("b", "b")],
            columnas=["i", "a", "b", "f(a)", "f(b)", "xr", "f(xr)", "tolerancia"],
            calcular_fn=lambda v: regla_falsa.calcular(
                parsear(v["fx"]), float(v["a"]), float(v["b"])
            )
        ).pack(fill="both", expand=True)

        # ── Newton ─────────────────────────────────────────
        tabs.add("Newton")
        MetodoFrame(
            tabs.tab("Newton"),
            titulo="Método de Newton",
            campos=[("f(x)", "fx"), ("x0", "x0")],
            columnas=["i", "xi", "f(xi)", "f'(xi)", "xr", "tolerancia"],
            calcular_fn=lambda v: newton.calcular(
                parsear(v["fx"]), parsear_derivada(v["fx"]), float(v["x0"])
            )
        ).pack(fill="both", expand=True)

        # ── Secante ────────────────────────────────────────
        tabs.add("Secante")
        MetodoFrame(
            tabs.tab("Secante"),
            titulo="Método de la Secante",
            campos=[("f(x)", "fx"), ("xi-1", "xi1"), ("xi", "xi")],
            columnas=["i", "xi-1", "xi", "f(xi-1)", "f(xi)", "xr", "tolerancia"],
            calcular_fn=lambda v: secante.calcular(
                parsear(v["fx"]), float(v["xi1"]), float(v["xi"])
            )
        ).pack(fill="both", expand=True)

        # ── Raíces Múltiples ───────────────────────────────
        tabs.add("Raíces Múltiples")
        MetodoFrame(
            tabs.tab("Raíces Múltiples"),
            titulo="Método de Raíces Múltiples",
            campos=[("f(x)", "fx"), ("x0", "x0")],
            columnas=["i", "xi", "f(xi)", "f'(xi)", "f''(xi)", "xr", "tolerancia"],
            calcular_fn=lambda v: raices_multiples.calcular(
                parsear(v["fx"]),
                parsear_derivada(v["fx"]),
                parsear_segunda_derivada(v["fx"]),
                float(v["x0"])
            )
        ).pack(fill="both", expand=True)

        # ── Müller ─────────────────────────────────────────
        tabs.add("Müller")
        MetodoFrame(
            tabs.tab("Müller"),
            titulo="Método de Müller",
            campos=[("f(x)", "fx"), ("x0", "x0"), ("x1", "x1"), ("x2", "x2")],
            columnas=["i", "x0", "x1", "x2", "f(x0)", "f(x1)", "f(x2)", "h0", "h1", "d0", "d1", "a", "b", "c", "x3", "error"],
            calcular_fn=lambda v: muller.calcular(
                parsear(v["fx"]), float(v["x0"]), float(v["x1"]), float(v["x2"])
            )
        ).pack(fill="both", expand=True)