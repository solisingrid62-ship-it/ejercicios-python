def costo_viaje(distancia):
    costo = distancia * 0.15 
    return costo

km = float(input("Digite la distancia en kilómetros:")) 

resultado = costo_viaje(km)  

print("El costo del pasaje es: ", resultado)