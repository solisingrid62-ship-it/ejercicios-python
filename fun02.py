# Saludar a un estudiante

# Creamos la funcion
def saludar(nombre, hora):
    if hora < 12:
        return f'¡Buenos dias, {nombre}!'
    elif hora < 18:
        return f'¡Buenas tardes, {nombre}!'
    else:
        return f'¡Buenas noches, {nombre}!'
    
# Verificamos la funcion
print(saludar('Maria Jose', 20))