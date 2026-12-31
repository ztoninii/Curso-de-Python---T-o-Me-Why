# %%

# Dicionarios são um conjunto de pares de chave/valor 
# {chave:valor}

dados_yago = {
            
            "nome":"Yago", 
            "sobrenome":"Tonini",
            "formacao":["estatistica", "bigdata datascience"],
            "Cargo":[ 
                {"nome": "ds jr.", "empresa": "tapps"},
                {"nome": "ds pl.", "empresa": "sas"},
                {"nome": "ds sr.", "empresa": "boticario"},
                {"nome": "ds espec.", "empresa": "via varejo"},
            ]
}

# Para acessar um valor em uma chave, temos que passar seu indice:
# dados_yago = ["nome"]
# Podemos usar (Chave) : String, Inteiros 
# Podemos usar (Valor) : Todas  

dados_yago = ["nome"] # Yago
dados_yago = ["formacao"][-1] # bigdata datascience
dados_yago = ["cargo"][-1]["empresa"] # via varejo
dados_yago["estado civil"] = "Solteiro" # adicionar dados novos 

# para adicionar dados novos ao dicionario:
# dados_yago["estado civil"] = "Solteiro"

# como saber a chaves do dicionario:
# dados_yago.keys() retorna as chaves 
# e para os valores:
# dados_yago.values() retorna os valores

# para saber os dois juntos: 
# dados_yago.items()  - .items e uma lista com tuplas que junta as chaves e os valores 

# %% 

dados_yago = {
            
            "nome":"Yago", 
            "sobrenome":"Tonini",
            "formacao":["estatistica", "bigdata datascience"],
            "Cargo":[ 
                {"nome": "ds jr.", "empresa": "tapps"},
                {"nome": "ds pl.", "empresa": "sas"},
                {"nome": "ds sr.", "empresa": "boticario"},
                {"nome": "ds espec.", "empresa": "via varejo"},
            ]
}

for i in dados_yago:
    print(i, "->", dados_yago[i])
    
# podemos fazer usando o .items 

for chave, valor in dados_yago.items():
    print(chave, "->", valor)
# %%
