# Três amigos Carlos, André e Felipe, vão rachar a conta do boteco. Carlos e André não pagam centavos.
valorConta = 245.64
andrePaga = int(input("Quanto André pagará? "))
carlosPaga = int(input("Quanto Carlos pagará? "))
felipePaga = valorConta - (andrePaga + carlosPaga)
print("André pagará: ", andrePaga)
print("Carlos pagará: ", carlosPaga)
print("Felipe pagará: ", felipePaga)