#simular lanzamiento de dos datos hasta que la suma sea 7, y mostrarcuantos intentos hubo
import random

intentos = 0

while True:
    num1 = random.randint(1, 6)
    num2 = random.randint(1, 6)
    intentos += 1
    print(f"Lançamento {intentos}: {num1} + {num2} = {num1 + num2}")
    
    if num1 + num2 == 7:
        break

print(f"Você precisou de {intentos} tentativas para obter a soma 7.")
