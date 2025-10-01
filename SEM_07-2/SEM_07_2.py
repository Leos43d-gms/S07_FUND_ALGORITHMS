import random

print("***************************************************")
print("*         BIENVENIDO AL JUEGO ADIVINADOR          *")
print("*                                                 *")
print("*      -Adivine un numero entre 1 y 20            *")
print("*      -Cuenta con 3 intentos                     *")
print("*      -Obtendrá una pista por cada intento       *")
print("*************************************************")

secreto = random.randint(1,20)
intentos = 3

while intentos > 0:
    num=int(input("\nIngrese un numero: "))

    if num==secreto:
        print("\nFelicidades, adivinaste el numero!")
        break
    else:
        intentos-=1
        if (num>secreto):
            print(f"\nPista: El numero es menor, le quedan {intentos} intentos")
        else:
            print(f"\nPista: El numero es mayor, le quedan {intentos} intentos")
else: print(f"\nJuego terminado, no logró adivnar el numero generado: {secreto}")
