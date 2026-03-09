horaNormal = int(input("Digite as horas normais trabalhadas: "))
horaExtra = int(input("Digite as horas extras trabalhadas: "))
valorHoraNormal = horaNormal * 10
valorHoraExtra = horaExtra * 15
salarioBruto = valorHoraNormal + valorHoraExtra
descontoDoGovernoDoAmor = salarioBruto * 0.1

print(f"O salário bruto é: R$ {salarioBruto:.2f}")
print(f"O desconto do governo do amor é: R$ {descontoDoGovernoDoAmor:.2f}")
print(f"O salário líquido é: R$ {salarioBruto - descontoDoGovernoDoAmor:.2f}")
