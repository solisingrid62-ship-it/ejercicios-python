# Creamos la función
def recomendacionClima(temperatura):
    if temperatura < 15:
        return "Abrigate bien"
    elif temperatura <= 25:
        return "Clima agradable"
    else:
        return "Hace calor, usa protector solar"

temperatura = float(input("Digite la temperatura: "))

# Mostrar resultado
print(recomendacionClima(temperatura))