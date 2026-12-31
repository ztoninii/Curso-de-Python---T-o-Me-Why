'''
    Pera: R$1,90
    Goiaba: R$2,10
    Abacaxi: R$3,20
    Jaca: R$5,90
    Laranja: R$0,90
    limão: R$1,25
    Maça: R$1,50
    Banana: R$2,70
    Uva: R$1,90

'''
# %%
# Jeito Burro
'''
fruta = input("Entre com o nome da fruta: ")

if fruta == "Pera":
    print("R$1,90")
elif fruta == "Goiaba": 
    print("R$2,10")
elif fruta == "Abacaxi": 
    print("R$3,20")
elif fruta == "Jaca": 
    print("R$5,90")
elif fruta == "Laranja": 
    print("R$0,90")
elif fruta == "limão": 
    print("R$1,25")
elif fruta == "Maça": 
    print("R$1,50")
elif fruta == "Banana": 
    print("R$2,70")
elif fruta == "Uva": 
    print("R$1,90")
else:
    print("Entre com uma fruta válida!")

'''
# %%
# Jeito mais bonito de se fazer 

fruta = input("Entre com o nome da fruta: ")

frutas = {
    
    "Pera" : "R$1,90",
    "Goiaba" : "R$2,10",
    "Abacaxi" : "R$3,20",
    "Jaca" : "R$5,90",
    "Laranja" : "R$0,90",
    "limão" : "R$1,25",
    "Maça" : "R$1,50",
    "Banana" : "R$2,70",
    "Uva" : "R$1,90",
    
}
if fruta in frutas:
    print(frutas[fruta])
else: 
    print("Entre com um valor válido!")