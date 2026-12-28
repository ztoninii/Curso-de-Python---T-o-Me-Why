# Faça um programa que receba um numero inteiro
# e calcule sua raiz quadrada e exiba o resultado.


num = int(input("Digite um número inteiro para calcular a sua raiz quadrada: "))

raiz_quadrada = num ** 0.5 # numero ** (1/2)
raiz_quadrada = round(raiz_quadrada, 4) # arredonda para 4 casas decimais

print("A raiz quadrada de", num, "é", raiz_quadrada)