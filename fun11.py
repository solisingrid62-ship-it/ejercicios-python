# Creamos la función
def obtenerCalificacion(nota):

    if nota >= 9:
        return "Sobresaliente"

    elif nota >= 8:
        return "Muy Bueno"

    elif nota >= 7:
        return "Bueno"

    elif nota >= 6:
        return "Aprobado"

    else:
        return "Reprobado"


# Pedimos los datos
nota = float(input("Digite la nota: "))

# Mostramos el resultado
print(obtenerCalificacion(nota))