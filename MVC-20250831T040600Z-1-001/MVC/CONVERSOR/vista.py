# vista.py
class VistaConversor:
    def mostrar_menu(self):
        print("\n=== Conversor de Monedas ===")
        print("1. Pesos -> Dólares (USD)")
        print("2. Pesos -> Euros (EUR)")
        print("3. Salir")

    def pedir_opcion(self):
        return input("Seleccione una opción: ")

    def pedir_cantidad(self):
        return float(input("Ingrese la cantidad en pesos: "))

    def mostrar_resultado(self, cantidad, moneda):
        print(f"Resultado: {cantidad:.2f} {moneda}")

    def mostrar_error(self, mensaje):
        print(f"Error: {mensaje}")
