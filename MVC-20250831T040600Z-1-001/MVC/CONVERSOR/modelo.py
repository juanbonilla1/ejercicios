# modelo.py
class ModeloConversor:
    def __init__(self):
        # Tasas de ejemplo (pueden actualizarse según necesidad)
        self.tasas = {
            "usd": 0.00026,   # 1 peso colombiano ≈ 0.00026 USD
            "eur": 0.00024    # 1 peso colombiano ≈ 0.00024 EUR
        }

    def convertir(self, cantidad, moneda_destino):
        if moneda_destino in self.tasas:
            return cantidad * self.tasas[moneda_destino]
        else:
            raise ValueError("Moneda no soportada")
