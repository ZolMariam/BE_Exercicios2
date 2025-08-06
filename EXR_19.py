#Encontrar el palindromo de las palabras!

palavra = input("Digite uma palavra: ")

# Convertir a minúsculas para evitar problemas con mayúsculas
palavra = palavra.lower()

# Invertir la palabra
invertida = palavra[::-1]

if palavra == invertida:
    print("É um palíndromo!")
else:
    print("Não é um palíndromo.")
