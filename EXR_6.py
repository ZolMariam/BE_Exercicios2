#Pida 10 numeros al usuario y diga cuantos de elos son positivos

positivos=0
negativos=0
for i in range(10):
    try:
        numero = int(input(f"Digite o N°{i + 1}: "))
        
        if numero > 0:
            print("O numero é positivo")
            positivos += 1
            
        elif numero < 0:
            print("O numero é negativo")
            negativos += 1
            
        else:
            print("O numero 0 nao e valido para valores - e +")
            
    except:
        print("Valor invalido. Tente de novo...")
        continue
            
print(f"Voce digitou {positivos} numeros positivos e {negativos} numeros negativos")