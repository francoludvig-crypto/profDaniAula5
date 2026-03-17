precoProduto = float(input("Digite o preço do produto: R$ "))
desconto = float(input("Digite o desconto em porcentagem: "))
valorDesconto = precoProduto * (desconto / 100)
precoFinal = precoProduto - valorDesconto

print(f"O preço final do produto com desconto é: R$ {precoFinal:.2f}")
