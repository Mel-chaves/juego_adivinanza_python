import random

#Para poder obtenter un número el 1 al 100. 
numero_secreto = random.randint(1, 101)
#Para poder tener otra variable a la cual poder asignarle True.
adivinado = False
cant_intentos = 0
cant_max_intentos = 5


print("Adiviná que número estoy pensando!")
print("Tenés 5 intentos!")
while not adivinado:
    if not cant_intentos < cant_max_intentos: #Si la cantidad de intentos es mayor a la cantidad máxima, se sale de bucle
        print("Game Over!\nTe quedaste sin intentos.")
        break

    ingreso = input("Introduce un número del 1 al 100:\n") #TODO: Convertir a interger
    numero = int(ingreso)
    if numero_secreto == numero:
        print("Adivinaste!")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado.") 
    else:
        print("El número es menor al ingresado.")  

    cant_intentos += 1 #Cada vez que se recorre el bucle, suma un intento. Si esta al pricipio, lo sumaría antes de recorrer el bucle         