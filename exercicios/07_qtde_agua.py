#%%
texto = """
Exercício 06 - Garrafa de água
Escolha a sua agua para comprar
(1) Água mineral - R$ 2,00
(2) Água com gás - R$ 3,00
(3) Água saborizada - R$ 2,50
"""

opcao = input(texto)

valor_item = 0
if opcao == "1":
    print("Você escolheu água mineral.")
    valor_item = 2.00
elif opcao == "2":
    print("Você escolheu água com gás.")
    valor_item = 3.00
elif opcao == "3":
    print("Você escolheu água saborizada.")
    valor_item = 2.50


if valor_item == 0:
    
    print("Opção inválida.")
    print("Por favor, entre com a porra da opção correta.")

else:
  
  qtde = input("Digite a quantidade de garrafas que deseja comprar: ")
  
  valor_total = valor_item * int(qtde)
  
  print(f"O valor da sua conta é R$ {valor_total:.2f}.")
# %%
