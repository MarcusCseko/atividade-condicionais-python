# Programa para verificar se um número é positivo, negativo ou zero

# Solicita ao usuário que insira um número
numero = int(input("Digite um número: "))

# Estrutura condicional para verificar a natureza do número
if numero > 0:
    print(f"O número {numero} é positivo.")
elif numero < 0:
    print(f"O número {numero} é negativo.")
else:
    print(f"O número é zero.")