# Calculadora de propinas
def calcularPropina(monto, porcentaje):
    propina = monto * (porcentaje / 100)
    return round(propina, 2)

# Programa principal
monto = float(input("Ingrese el monto de la cuenta: "))
porcentaje = float(input("Ingrese el porcentaje de propina: "))

resultado = calcularPropina(monto, porcentaje)

print("La propina a dejar es:", resultado)