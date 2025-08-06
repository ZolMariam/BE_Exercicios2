#PIDA AL usuario digitar cuantas notas quiera y que cierre con -1. calcular y mostra el promedio

suma = 0
quantas = 0

while True:
    nota=float(input("Digite a nota: "))
    
    if nota == -1:
        print("\nFechando programa...\n")
        break
    
    suma += nota
    quantas += 1
    
if quantas > 0:
    media = suma / quantas
    print("A midia de notas e de:",media,"\n")
    
else:
    print("erro")
