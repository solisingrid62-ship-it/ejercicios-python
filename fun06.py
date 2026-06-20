# Convensor de edad de perro

def edadPerro(edadHumana):
    if edadHumana == 1:
        return 15
    elif edadHumana == 2:
        return 24
    else:
        return 24 + (edadHumana, 2) * 5


# Programa principal
edad = int(input("Ingrese la edad humana del perro: "))

resultado = edadPerro(edad)

print (edadPerro())
