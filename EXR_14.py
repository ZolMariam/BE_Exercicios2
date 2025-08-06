#Pedir al usuario un numero y mostrar los primeros terminos de la secuencia de fibonacci

n = int(input("Digite um número: "))

a = 0
b = 1

print("Sequência de Fibonacci até", n, ":")

while a <= n:
    print(a, end=" ")
    a, b = b, a + b
