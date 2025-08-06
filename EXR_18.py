#Valor de cedulas

valor = int(input("digite o valor da cedula: "))

lista_vlrs = [100, 50, 20, 10, 5, 2, 1]

for cedula in lista_vlrs:
    if valor >= cedula:
        q = valor // cedula
        valor = valor % cedula
        print(f"{q} nota/s de R${cedula}")
        