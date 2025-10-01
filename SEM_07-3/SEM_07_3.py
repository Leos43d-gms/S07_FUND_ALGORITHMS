while True:
    num = int(input("Ingrese un numero entero: "))
    suma = 0

    for i in range (1,num+1):
        print(i, end=" ")
        suma += i
    print("\n\nSuma: ",suma)

    opc=input("\nDesea continuar?(S/N): ")
    if opc == "N":
        break
