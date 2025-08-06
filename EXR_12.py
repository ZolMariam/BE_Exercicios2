#el pc elige un numero del 1 al 100. el usuario adivina...
import random

numero = random.randint(1 , 100)

print("Adivinha o numero de 1 a 100!!")

while True:
    try:
        adivinar = int(input("Chuta um número: "))
        if adivinar == numero:
            print("Acertou!!")
            break
        
        elif adivinar > numero:
            print("Quase! Tenta um numero menor...")
            
        elif adivinar < numero:
            print("Quase! Tenta um numero maior...")
            
        else:
            print("Digite um numero")
            
    except:
        print("Valor invalido... Tente nvamente")