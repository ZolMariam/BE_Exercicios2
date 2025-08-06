#Pedir numero al usuario decir un nuemro y decir si es primo

numero= int(input("Digite seu numerito: "))

if numero < 2:
    print("Nao e primo.")
    
else:
    primo = True
    for i in range(2 , numero):
        if numero % i == 0:
            primo = False
            break
    
    if primo:
        print("É primo")
        
    else:
        print("Não é primo")