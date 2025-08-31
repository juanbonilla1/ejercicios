import tkinter as tk

# ----------------- MODELO -----------------
class Modelo:
    def __init__(self):
        self.valor = 0
        self.observadores = []

    def agregar_observador(self, observador):
        self.observadores.append(observador)

    def notificar(self):
        for obs in self.observadores:
            obs.actualizar(self.valor)

    def incrementar(self):
        self.valor += 1
        self.notificar()

    def decrementar(self):
        self.valor -= 1
        self.notificar()

    def reiniciar(self):
        self.valor = 0
        self.notificar()


# ----------------- VISTA -----------------
class Vista(tk.Frame):
    def __init__(self, master, controlador):
        super().__init__(master)
        self.controlador = controlador
        self.pack()

        self.etiqueta = tk.Label(self, text="0", font=("Arial", 24))
        self.etiqueta.pack(pady=10)

        # BOTONES ORIGINALES (SE MANTIENEN TODOS)
        boton_sumar = tk.Button(self, text="Incrementar", command=self.controlador.incrementar)
        boton_sumar.pack(side=tk.LEFT, padx=5)

        boton_restar = tk.Button(self, text="Decrementar", command=self.controlador.decrementar)
        boton_restar.pack(side=tk.LEFT, padx=5) 
        
        boton_reset = tk.Button(self, text="Reiniciar", command=self.controlador.reiniciar)
        boton_reset.pack(side=tk.LEFT, padx=5)

        # BOTONES ADICIONALES QUE PIDEN (+ y -) - SE AGREGAN SIN ELIMINAR NADA
        boton_mas_simple = tk.Button(self, text="+", command=self.controlador.incrementar,
                                    font=("Arial", 14), width=3)
        boton_mas_simple.pack(side=tk.LEFT, padx=5)

        boton_menos_simple = tk.Button(self, text="-", command=self.controlador.decrementar,
                                      font=("Arial", 14), width=3)
        boton_menos_simple.pack(side=tk.LEFT, padx=5)

    def actualizar(self, valor):
        self.etiqueta.config(text=str(valor))


# ----------------- CONTROLADOR -----------------
class Controlador:
    def __init__(self, modelo):
        self.modelo = modelo

    def incrementar(self):
        self.modelo.incrementar()

    def decrementar(self):
        self.modelo.decrementar()

    def reiniciar(self):
        self.modelo.reiniciar()


# ----------------- MAIN -----------------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Ejemplo MVC con Tkinter")

    modelo = Modelo()
    controlador = Controlador(modelo)
    vista = Vista(root, controlador)

    modelo.agregar_observador(vista)

    root.mainloop()