#Pida un numero al usuario y muestre el factorial de ese numero

numero = int(input("Digite un numero: "))

ftr = 1

for i in range(1 , numero + 1):
    ftr = ftr * i
print(f"Fator de {numero} = {ftr}")