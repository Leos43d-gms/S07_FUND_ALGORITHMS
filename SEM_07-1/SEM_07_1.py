p = i = 0

while True:
    nums=int(input("Ingrese un número entero: "))

    if nums<0: break
    if nums%2 ==0: p+=1
    else: i+=1

print("\nCantidad de nums. pares: ",p)
print("Cantidad de nums. impares: ",i)
