# Calcular precio con IVA 

# Definamos la funcion que nos devolvera e precio 
# de un articulo con IVA incluido
def calcularPrecioConIVA(precio):
    total = precio * 1.13
    return round(total, 2)

# Comprobamos la funcion calcularPrecioConIVA
precioProducto = float(input("Digite el precio del producto: "))

print(f"Prcio del producto: {precioProducto}")
print(f"Precio con IVA: {calcularPrecioConIVA(precioProducto)}")