#pide 5 numeros al usuario y muesta la suma de ellos al final

soma = 0
for i in range(5):
    pregunta=int(input("Digite um numero: "))
    soma += pregunta 
    
print(f"A soma de tudos os numeros é: {soma}")