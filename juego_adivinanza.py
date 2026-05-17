
import random


numero_secreto = random.randint (0,100)
cant_intentos = 0
max_intentos = 5
adivinado = False
print("Bienvenido al juego de adivinanza. Inicia el Desafio")

while not adivinado and cant_intentos < max_intentos:
    numero = int(input("introduce un numero del 1 al 99: "))

    if numero == numero_secreto:
        print("felicidades, haz adivinado el numero secreto")
        adivinado = True

    elif numero < numero_secreto:
        print ("el numero secreto es mayor al numero ingresado")
    else:
    
        print("El numero secreto es menor al numero ingresado")

    cant_intentos += 1

if not cant_intentos<max_intentos:
    print("GAME OVER")



