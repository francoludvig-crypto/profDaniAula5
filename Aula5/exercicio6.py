salarioMinimo = float(input("Digite o valor do salário mínimo: "))
salarioFuncionario = float(input("Digite o valor do salário do funcionário: "))

quantidadeSalarios = salarioFuncionario / salarioMinimo
print(f"O funcionário recebe {quantidadeSalarios:.2f} salários mínimos.")