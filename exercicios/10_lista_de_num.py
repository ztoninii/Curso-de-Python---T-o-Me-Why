# %%
# Escreva um programa que receba uma lista de números do usuário e conte quantas vezes um número específico aparece na lista. Solicite ao usuário um número e exiba a contagem

lista_numeros = [1, 2, 3, 4, 5, 2, 3, 2, 1, 4, 5]

num = input("Entre com um número:")
num = int(num)

contador = 0
for i in lista_numeros:
    if i == num:
        contador += 1

print("O número", num, "aparece", contador, "vezes na lista.")


# %%
