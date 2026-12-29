# %%
# o For vai percorrer cada letra da string e imprimir uma por vez

nome = "Yago Tonini"

for letra in nome:
    print(letra)
 
# %%
numero = 2 
max_numero = 100

for i in range(1, max_numero + 1):
    print (numero, "x", i, "=", numero * i)

#range é um tipo de sequência imutável (geralmente chamado de função embutida range()) que gera números inteiros sob demanda dentro de um intervalo, sem guardar todos eles na memória de uma vez

# %%

# Quais numeros são divisiveis por 4 no intervalo de 4 a 100?

for i in range(4, 101):
    if i % 4 == 0:
        print (i, "é divisível por 4")
# %%

# While usado para condições logicas, já o for é usado para percorrer uma sequência de elementos, como listas, tuplas, strings ou intervalos numéricos.