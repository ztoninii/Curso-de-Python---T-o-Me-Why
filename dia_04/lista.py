# %%
# Uma maneira de criar uma lista é utilizando colchetes []
idades = [15, 20, 25, 30, 35, 40, 45, 50]

print(idades)
print("Qtde idades: ", len(idades))
print("Soma das idades: ", sum(idades))
print("Média das idades: ", sum(idades) / len(idades))
print("Menor idade: ", min(idades))
print("Maior idade: ", max(idades) n )

# %%
yago = ["Yago", 20, "Programador", "Brasileiro", "São Paulo"]
type(yago)
print(yago)

# idade 
print(yago[1])

# nome
print(yago[0])

# profissão
print(yago[2])

# %%
yago = ["Yago", 20, "Programador", "Brasileiro", "São Paulo",
          [Matemática, Física, Química, Biologia], 
          ["Python", "Java", "C#", "JavaScript"]]

print ("Tamanho da lista: ", len(yago))

print(yago[6][0]) # Python
# seria a mesma coisa que:
# ling = yago[6]
# primeira_ling = ling[0]
# print(primeira_ling)

tamanho = len(yago) # tamanho da lista 

pos = tamanho - 1 # posição do último elemento da lista 

yago[pos][0] # Python

lengs = yago[pos] # lista de linguagens

yago[pos][len(lengs) - 1] # JavaScript

# Pode usar também:
yago[-1][-1] # JavaScript

# %%
yago = ["Yago", 20, "Programador", "Brasileiro", "São Paulo",
        [ "Matemática", "Física", "Química", "Biologia" ],
        [2, 4, 6, 8, 10]] 

yago[0:3] # ['Yago', 20, 'Programador'] Primeiros 3 elementos da lista

# yago [start:stop] -> start e o começo do slice e stop é o fim do slice (não incluso)
# yago [start:stop:step] -> start e o começo do slice e stop é o fim do slice (não incluso) e step é o passo do slice

yago [5][2:] # ['Química', 'Biologia'] Pega os elementos da posição 2 até a posição 4 (não incluso)

num = yago[6]
num[::-1] # [10, 8, 6, 4, 2] Inverte a lista