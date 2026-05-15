import customtkinter as ctk

class MetodoFrame(ctk.CTkFrame):
    def __init__(self, parent, titulo, campos, columnas, calcular_fn):
        super().__init__(parent)
        self.calcular_fn = calcular_fn
        self.columnas = columnas
        self.inputs = {}

        # Título
        ctk.CTkLabel(self, text=titulo, font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(16, 8))

        # Inputs
        frame_inputs = ctk.CTkFrame(self)
        frame_inputs.pack(pady=8, padx=16, fill="x")

        for i, (label, key) in enumerate(campos):
            ctk.CTkLabel(frame_inputs, text=label).grid(row=0, column=i*2, padx=(12,4), pady=8)
            entry = ctk.CTkEntry(frame_inputs, width=160)
            entry.grid(row=0, column=i*2+1, padx=(0,12), pady=8)
            self.inputs[key] = entry

        # Botón
        ctk.CTkButton(self, text="Calcular", command=self.calcular).pack(pady=8)

        # Mensaje de error
        self.label_error = ctk.CTkLabel(self, text="", text_color="red")
        self.label_error.pack()

        # Resultado final
        self.label_resultado = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=13, weight="bold"))
        self.label_resultado.pack(pady=4)

        # Tabla
        self.frame_tabla = ctk.CTkScrollableFrame(self)
        self.frame_tabla.pack(pady=8, padx=16, fill="both", expand=True)

    def calcular(self):
        self.label_error.configure(text="")
        self.label_resultado.configure(text="")
        for w in self.frame_tabla.winfo_children():
            w.destroy()
        try:
            valores = {k: e.get() for k, e in self.inputs.items()}
            filas = self.calcular_fn(valores)
            self._mostrar_tabla(filas)
            ultimo_xr = filas[-1][self.columnas.index("xr") if "xr" in self.columnas else self.columnas.index("x3")]
            self.label_resultado.configure(text=f"Resultado: {ultimo_xr:.7f}")
        except Exception as ex:
            self.label_error.configure(text=f"Error: {ex}")

    def _mostrar_tabla(self, filas):
        # Encabezados
        for j, col in enumerate(self.columnas):
            ctk.CTkLabel(
                self.frame_tabla, text=col,
                font=ctk.CTkFont(weight="bold"),
                fg_color=("#2B5EA7", "#1a3a6b"),
                text_color="white",
                corner_radius=4,
                width=90
            ).grid(row=0, column=j, padx=2, pady=2, sticky="ew")

        # Filas
        for i, fila in enumerate(filas):
            es_ultima = (i == len(filas) - 1)
            bg = ("#d4edda", "#1a4a2a") if es_ultima else (None, None)
            for j, val in enumerate(fila):
                texto = str(int(val)) if j == 0 else f"{val:.4f}" if isinstance(val, float) else str(val)
                lbl = ctk.CTkLabel(
                    self.frame_tabla, text=texto,
                    width=90,
                    fg_color=bg if es_ultima else ("gray95", "gray20"),
                    corner_radius=2
                )
                lbl.grid(row=i+1, column=j, padx=2, pady=1, sticky="ew")