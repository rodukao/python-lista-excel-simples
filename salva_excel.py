import pandas as pd

funcionarios: list = []


def pega_nascimento(nome: str):
    while True:
        try:
            idade = input(
                f"Olá, {nome}! Por favor insira seu ano de nascimento: ")
            idade_2030 = 2030 - int(idade)
            if 2030 - idade_2030 < 0:
                print("Entrada inválida. O ano deve ser menor do que 2030.")
                continue
            return idade_2030
        except ValueError:
            print("Entrada inválida. O ano deve seguir o formato: 'aaaa' (ex 1988).")


with open("equipe.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        funcionario = linha.strip().split(",")

        dados_funcionario = {}
        dados_funcionario["Nome"] = funcionario[0]
        dados_funcionario["Cargo"] = funcionario[1]
        dados_funcionario["Idade em 2030"] = pega_nascimento(
            dados_funcionario["Nome"])

        funcionarios.append(dados_funcionario)

df = pd.DataFrame(funcionarios)
df.to_excel("relatorio_equipe.xlsx", index=False)

print("🚀 Planilha gerada com sucesso!")
