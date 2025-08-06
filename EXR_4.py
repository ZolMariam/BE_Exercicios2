#Pida un numero al usuario e imprima la tabla de multiplicar de ese numero hasta el 10

numero= int(input("Digite un numero: "))

for i in range(1 , 11):
    print(f"{numero} x {i} = {numero * i}")