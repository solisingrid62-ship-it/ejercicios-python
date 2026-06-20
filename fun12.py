# Calculadora de descuento

def precioFinal(precio, cantidad):

    subtotal = precio * cantidad

    if cantidad >= 10:
        descuento = subtotal * 0.10

    elif cantidad >= 5:
        descuento = subtotal * 0.05

    else:
        descuento = 0

    total = subtotal - descuento

    return round(total, 2)


# Pedimos los datos
precio = float(input("Digite el precio del producto: "))
cantidad = int(input("Digite la cantidad: "))

# Mostramos el resultado
print(f"Total a pagar: ${precioFinal(precio, cantidad)}")