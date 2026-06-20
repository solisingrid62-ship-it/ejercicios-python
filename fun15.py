# Ejercicio 10
# Simulador de ahorro mensual

# Creamos la función
def ahorroFuturo(ahorroMensual, meses, tasa):

    total = 0

    for i in range(meses):
        total = (total + ahorroMensual) * (1 + tasa)

    return round(total, 2)


# Pedimos los datos
ahorroMensual = float(input("Digite el ahorro mensual: "))
meses = int(input("Digite la cantidad de meses: "))
tasa = float(input("Digite la tasa de interes: "))

# Mostramos el resultado
print(f"Monto acumulado: ${ahorroFuturo(ahorroMensual, meses, tasa)}")