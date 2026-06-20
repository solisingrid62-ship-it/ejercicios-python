# Verifica de contraseña basica

def es_contrasena_segura(contrasena):
    if len(contrasena) > 8:
        return True 
    else: 
        return False
    
clave = input("Digite la contrasena: ")  
resultado = es_contrasena_segura(clave) 
print(resultado)