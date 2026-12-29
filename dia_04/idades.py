# %%
'''
idades = [20, 25, 30, 35, 40, 45, 50]
print(idades)

idades.append(55) # Adiciona um elemento no final da lista
print(idades)
'''

# %%

idades = []

while True:
    idade = input("Digite uma idade: ")
    
    if idade == "":
        break
    
    idades.append(int(idade))

print("Idades digitadas: ", idades)
qtde_idades = len(idades)

media = sum(idades) / len(idades)
print("Média das idades: ", media)

min_idade = min(idades)
print("Menor idade: ", min_idade)

max_idade = max(idades)
print("Maior idade: ", max_idade)
# %%
