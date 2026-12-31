# %%

dados_yago = [17, 1, "solteiro", "sonho de ser dev"]

dados_yago.append("Curso com o professor Teo")
dados_yago[0] = 29
dados_yago

# %%
# a tupla são listas que não podem ser alteradas!
# tupla_yago = 17, 1, "solteiro", "sonho de ser dev"
tupla_yago = (17, 1, "solteiro", "sonho de ser dev", ["maria", "clara"])

print(type(tupla_yago))
print(tupla_yago)

# %%
# como podemos inserir listas e dicionarios na tupla, tambem podemos mudar essas listas e dicionarios. Ex:

tupla_yago[-1].append("ana")
tupla_yago
