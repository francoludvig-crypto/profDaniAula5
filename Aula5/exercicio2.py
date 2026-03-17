partAgua = 0.8
partSuco = 0.2

qtdRefresco = float(input("Insira a quantidade de refrigerante em litros: "))

# Cálculo da quantidade de água e suco
qtdAgua = qtdRefresco * partAgua
qtdSuco = qtdRefresco * partSuco

print(f"A quantidade de água necessária é: {qtdAgua:.2f} litros")
print(f"A quantidade de suco necessária é: {qtdSuco:.2f} litros")

