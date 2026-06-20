# Calcular promedio de notas de un etudiante

# Creamos la funcion para calcular el promedio
def calcularPromedio(notas):
    promedio = sum(notas) / len(notas)
    return round(promedio, 1)

# Declaramos la variable notasEstudiante
notasEstudiantes = []

# Leemos los datos del estudiante
nombre = input("Digite el nombre del estudiante: ")
n = int(input("Digite la cantidd de notas a procesar: "))
for i in range(n):
    print(f"Nota {i+1}:")
    notasEstudiantes.append(float(input("Digite la nota: ")))

# Mstramos los resultados
print(f"Estudiantes: {nombre}")
print(f"Notas: {notasEstudiantes}")
print(f"Promedio: {calcularPromedio(notasEstudiantes)}")