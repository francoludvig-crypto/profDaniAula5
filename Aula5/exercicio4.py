salarioBase = 1955.20
comissao = 0.04

valorVendas = float(input("Insira o valor total das vendas: R$ "))
valorComissao = valorVendas * comissao
salarioFinal = salarioBase + valorComissao
print(f"O salário final do vendedor é: R$ {salarioFinal:.2f}")
