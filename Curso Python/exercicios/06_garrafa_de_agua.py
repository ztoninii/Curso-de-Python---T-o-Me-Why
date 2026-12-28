#%%
texto = """
Exercício 06 - Garrafa de água
Escolha a sua agua para comprar
(1) Água mineral
(2) Água com gás
(3) Água saborizada
"""

opcao = input(texto)
conta = 0

if opcao == "1":
    print("Você escolheu água mineral.")
    conta = 2.00
elif opcao == "2":
    print("Você escolheu água com gás.")
    conta = 3.00
elif opcao == "3":
    print("Você escolheu água saborizada.")
    conta = 2.50
    
if conta == 0:
    print("Opção inválida.")
    print("Por favor, entre com a porra da opção correta.")
    
else:
    print(f"O valor da sua conta é R$ {conta:.2f}.")