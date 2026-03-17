cent1 = int(input("Insira a quantidade de moedas de 1 centavo: "))
cent5 = int(input("Insira a quantidade de moedas de 5 centavos: "))
cent10 = int(input("Insira a quantidade de moedas de 10 centavos: "))
cent25 = int(input("Insira a quantidade de moedas de 25 centavos: "))
cent50 = int(input("Insira a quantidade de moedas de 50 centavos: "))
brl1 = int(input("Insira a quantidade de moedas de 1 real: "))

qtdTotalMoedas = cent1 + cent5 + cent10 + cent25 + cent50 + brl1
valorTotal = (cent1 * 0.01) + (cent5 * 0.05) + (cent10 * 0.10) + (cent25 * 0.25) + (cent50 * 0.50) + (brl1 * 1.00)

# Função para converter o valor total em reais para satoshis
def convert2Satoshi(valor):
    taxaConversao = 100000000
    return valor * taxaConversao


# Função para converter o valor total em reais para bitcoins
def convert2BTC(valor):
    taxaConversao = 0.0000025 
    return valor * taxaConversao

print(f"A quantidade total de moedas é: {qtdTotalMoedas}")
print(f"O valor total em reais é: R$ {valorTotal:.2f}")
print(f"O valor total em satoshis é: {convert2Satoshi(valorTotal)}")
print(f"O valor total em bitcoins é: {convert2BTC(valorTotal):.8f}")