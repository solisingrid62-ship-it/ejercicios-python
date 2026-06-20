dias = []

sumaTemperaturaMaxima = sumaTemperaturaMinima = 0
n = int(input("¿Cuantos dias se van a registrar?"))

for i in range (n):
    print(f"\nTemperatura {i+1}")
    dia = input("Nombre del dia: ")
    maxima = float(input("Temperatura maxima: "))
    minima = int(input("Temperatura minima: "))
    dias.append({dia, maxima, minima})

#sumamos las temperaturas maximas y minimas
sumaTemperaturaMaxima += maxima
sumaTemperaturaMinima += minima

#mostramos el promedio de las temperaturas maximas y minimas
print(f"Promedio temperatura maximas:{sumaTemperaturaMaxima/n}")
print(f"Promedio temperatura minima:{sumaTemperaturaMinima/n}")

#mostramos los dias con diferencia de temperaturas
for i in range (n):
    if dias [i][1] - [i][2] > 10:
        print(dias[i])

print(f"\nTemperatura:{dias}")
