#Pedir un numero entero y muestre su representacion en codigo binario SIN usar bin()

num = int(input("Digite seu numero para descubrir seu equivalente binario: "))

binario = ""

while num > 0:
    resto = num % 2
    binario = str(resto) + binario
    
    num = num // 2
    
print(f"binario de {num} seria: {binario}")
