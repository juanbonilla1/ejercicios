# controlador.py
from modelo import ModeloConversor
from vista import VistaConversor

class ControladorConversor:
    def __init__(self):
        self.modelo = ModeloConversor()
        self.vista = VistaConversor()

    def ejecutar(self):
        while True:
            self.vista.mostrar_menu()
            opcion = self.vista.pedir_opcion()

            if opcion == "1":
                cantidad = self.vista.pedir_cantidad()
                resultado = self.modelo.convertir(cantidad, "usd")
                self.vista.mostrar_resultado(resultado, "USD")

            elif opcion == "2":
                cantidad = self.vista.pedir_cantidad()
                resultado = self.modelo.convertir(cantidad, "eur")
                self.vista.mostrar_resultado(resultado, "EUR")

            elif opcion == "3":
                print("Saliendo del conversor...")
                break
            else:
                self.vista.mostrar_error("Opción no válida")
