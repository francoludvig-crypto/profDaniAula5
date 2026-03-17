#monitor de salário x contas à pagar
salario = float(input("Digite o valor do seu salário: "))
conta1 = float(input("Digite o valor da conta 1: "))
conta2 = float(input("Digite o valor da conta 2: "))

juros = 0.02

def calcular_juros():
    valor_juros1 = conta1 * juros
    valor_juros2 = conta2 * juros
    return valor_juros1, valor_juros2

print("Salário: R$", salario)
print("Conta 1: R$", conta1)
print("Conta 2: R$", conta2)

# Verificar se o salário é suficiente para pagar as contas
if salario >= (conta1 + conta2):
    print("Pague as contas")
else:
    print("Não é possível pagar as contas. Você tem um déficit de R$", (conta1 + conta2) - salario)
    print('Renegocie as contas!')

#Sobra do salário após pagar as contas
sobra = salario - (conta1 + conta2)
print("Sobra do salário após pagar as contas: R$", sobra)