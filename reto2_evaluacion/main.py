from series_validator import SeriesValidator

def main():

    numeros = [7, 12, 17, 22, 27]

    serie = SeriesValidator(numeros)

    print("Serie ingresada:")
    print(numeros)

    print("\nTabla de diferencias:")
    print(serie.calcular_diferencias())

    if serie.es_progresion_aritmetica():
        print("\nResultado: La serie ES una progresión aritmética")
    else:
        print("\nResultado: La serie NO es una progresión aritmética")


if __name__ == "__main__":
    main()