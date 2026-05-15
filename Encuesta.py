# necesita que se ingrese los datos
# basicos de los estudiantes
# nombre -> largo minimo 3 caracteres (sin numeros)
# edad -> mayor de edad (hasta 80 años)
# nickname -> largo minimo 3 caracteres y sin espacios en medio
# sexo -> femenino (F) masculino (M) 
# contraseña -> minimo 12 caracteres
#               sin espacios en blanco
#               con minimo 1 caracter
#               con minimo 2 numeros
# semestre -> numero entre 1 y 6
# si posee mas de 20 años y es de 2 o tercer semestre 
# sera "Beneficio Eximido de Prueba Transversal"

while True:
    nombre = input("Ingrese Nombre:")
    if len(nombre)>=3 and nombre.isalpha():
        break
    else:
        print("nombre minimo 3 caracteres y sin numeros")

while True:
    try:
        edad = int(input("Ingrese Edad:"))
        if edad>=18 and edad<=80:
            break
        else:
            print("edad entre 18 y 80")
    except:
        print("ingrese edad numerica")
        
# nickname -> largo minimo 3 caracteres y sin espacios en medio    
while True:
    nickname= input("Ingrese NickName:")
    if len(nickname)>=3 and "" not in nickname:
        break
    else:
        print("largo minimo 3 y sin espacios en blanco")

        
sexo=input("Ingrese Sexo:")
contrasena=input("Ingrese Contraseña:")
semestre= int(input("Ingrese Semestre:"))

