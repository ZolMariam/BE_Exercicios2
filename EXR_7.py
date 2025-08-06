#Leer 5 numeros y mostrar el ayor y el menor digitados
mayor = None
menor = None

for i in range(5):
    numero=int(input("Digite seu numero: "))
    
    if i == 0:
       mayor = numero
       menor = numero
       
    else:
        if numero > mayor:
            mayor = numero
            
        if numero < menor:
            menor = numero

print(f"\n Maior numero de todos: {mayor}")
print(f"\n Menor numero de todos: {menor}\n")