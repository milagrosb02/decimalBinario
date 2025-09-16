def binario(decimal):
    binario = ""

    # mientras la división entera por 2 no sea 0
    while decimal // 2 != 0:

        # el resto de dividir por 2 es el bit menos significativo actual
        # concatena
        binario = str(decimal % 2) + binario

        # reduce el número para procesar el siguiente bit
        decimal = decimal // 2

        # cuando el bucle termina, 'decimal' es 0 o 1; devuelve junto con los bits ya acumulados
    return str(decimal) + binario

numero = int(input("Ingresar número y será convertido en binario: "))
print(binario(numero))