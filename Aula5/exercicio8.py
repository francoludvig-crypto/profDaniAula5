anoNascimento = int(input("Digite o ano de nascimento: "))
anoAtual = int(input("Digite o ano atual: "))
idadeAnos = anoAtual - anoNascimento

def calcularIdade(idadeAnos):
    idadeMeses = idadeAnos * 12
    idadeSemanas = idadeAnos * 52
    idadeDias = idadeAnos * 365
    idadeHoras = idadeDias * 24
    print(f"Idade em anos: {idadeAnos}")
    print(f"Idade em meses: {idadeMeses}")
    print(f"Idade em semanas: {idadeSemanas}")
    print(f"Idade em dias: {idadeDias}")
    print(f"Idade em horas: {idadeHoras}")

calcularIdade(idadeAnos)