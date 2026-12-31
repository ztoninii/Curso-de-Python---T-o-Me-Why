# %%

dados = {}

while True:
    frase = input("Entre com a frase: ")
    if frase == "":
        break
    
    if frase not in dados:
        dados[frase] = 1 
    else:
        dados[frase] += 1
        
for i in dados:
    print(i, "->", dados[i]) 
    
"""
 Caso de colocar em ordem do maior para o menor:
 
    items = list(frases.items())
    items.sort(key=lambda x: x[-1], reverse=True)
    
    for i,j in items:
        print(i, "->", j)
  
"""

    


# %%
