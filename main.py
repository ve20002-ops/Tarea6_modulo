import csv
import unicodedata

class conversion:
    def __init__(self, unidad_inicial, cantidad, unidad_final):
        self.unidad_inicial = unidad_inicial
        self.cantidad = cantidad
        self.unidad_final = unidad_final
    @staticmethod
    def multipli(a, b):
        try:
            a = float(a)
            b = float(b)
            return a * b
        except ValueError:
            print("Error: ambos valores deben ser números.")
        return None
    #Quita las tide de las palabras por ejemplo centímetro
    

    @staticmethod
    def normalizar(texto):
        texto = texto.lower().strip()
        texto = unicodedata.normalize('NFD', texto)
        texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
        return texto
    # Esta función determina el factor de conversión de cualquier unidad a metros.
    def factor_metro(self,texto):
        nuevo = self.normalizar(texto)
        with open("Factores.txt","r") as archivo: 
            for linea in archivo:
                nombre, factor=linea.split()
                if nuevo==nombre:
                    return float(factor)

# Esta función determina el factor de conversión de metros a cualquier unidad de medida.
    

    def factor_unidad(self,texto):
        nuevo1 = self.normalizar(texto)
        with open("factores.csv", newline='', encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo, delimiter=";")
            for fila in lector:
                if fila["codigo"] == nuevo1:
                    return float(fila["factor"])
        return None

    def convertir(self):
        factor1 = self.factor_metro(self.unidad_inicial)
        factor2 = self.factor_unidad(self.unidad_final)

        if factor1 is None or factor2 is None:
            print("Error: unidad no encontrada.")
            return None

        resultado = self.multipli(self.cantidad, self.multipli(factor1, factor2))

        return print(f"{self.cantidad} {self.unidad_inicial} equivalen a {resultado} {self.unidad_final}")

   
# --- PROGRAMA PRINCIPAL ---
if __name__ == "__main__":
    def factor_conversion():
        a = input("Unidad en la que se encuentra: ")
        b = float(input("Cantidad: "))
        c = input("Unidad que desea convertir: ")

        conv = conversion(a, b, c)
        conv.convertir()


    factor_conversion()










