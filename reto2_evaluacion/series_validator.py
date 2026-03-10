import pandas as pd

class SeriesValidator:

    def __init__(self, numeros):
        # Crear DataFrame con los números
        self.df = pd.DataFrame({"numeros": numeros})

    def calcular_diferencias(self):
        # Calcular la diferencia entre números consecutivos
        self.df["diferencia"] = self.df["numeros"].diff()
        return self.df

    def es_progresion_aritmetica(self):
        # Obtener las diferencias y eliminar el primer NaN
        diferencias = self.df["numeros"].diff().dropna()

        # Verificar si todas las diferencias son iguales
        return diferencias.nunique() == 1