from entidades.envío import Envio

class EnvioTerrestre(Envio):

    def __init__(self, cliente: str, dirección: str, peso: float, distancia: float, tarifa_combustible: float):
        super().__init__(cliente, dirección, peso, distancia)
        self.tarifa_combustible = tarifa_combustible


    def calcular_costo(self) -> float:
        try: 
            costo_base = self.calcular_costo_base()
            total = costo_base + self.tarifa_combustible
            return total
        except:
            return 0

