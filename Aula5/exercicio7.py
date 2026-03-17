tabuadaNumero = int(input("Digite um número para ver a tabuada: "))
print(f"Tabuada do {tabuadaNumero}:")
for i in range(1, 11):
    resultado = tabuadaNumero * i
    print(f"{tabuadaNumero} x {i} = {resultado}")

