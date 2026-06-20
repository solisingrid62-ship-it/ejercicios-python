def calcularIMC(peso, altura):
    imc = peso / (altura ** 2)
    if imc < 18.5:
        estado = "Bajo peso"
    elif imc < 25:
        estado = "Peso normal"
    elif imc < 30:
        estado = "Sobrepeso"
    else:
        estado = "Obesidad"
    return round(imc, 2), estado

peso = float(input("Digite el peso: "))
altura = float(input("Digite la altura: "))

imc, estado = calcularIMC(peso, altura)

print(f"IMC: {imc}")
print(f"Estado: {estado}")