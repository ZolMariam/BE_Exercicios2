#pedir un numero al usuario y decir si es perfecto. 

divisores = 0

usernumber= int(input("Digita teu numero para descubrir si es PERFECTO: "))

for i in range(1 , usernumber):
    if usernumber % i == 0:
        divisores += i
        
if divisores == usernumber:
    print("Seu numero é PERFEITOOO")
        
else:
    print("Seu numero nao é perfeito... ")
