#Litragens Refrigerante em ml
litragemLata = 350
litragemGarrafa = 600
litragemLitrao = 2000

#Quantidade por formato
qtdLata = int(input("Digite a quantidade de latinhas: "))
qtdGarrafa = int(input("Digite a quantidade de garrafas 600ml: "))
qtdLitrao = int(input("Digite a quantidade de garrafas de 2 litros: "))

#Calculo do total de ml
totalML = (litragemLata * qtdLata) + (litragemGarrafa * qtdGarrafa) + (litragemLitrao * qtdLitrao)
print("Quantidade total comprada: ", totalML, "ml")