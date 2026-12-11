def validar_emprestimo(nome_texto, dias_texto):
    nome = nome_texto.strip()
    prazo = dias_texto.strip()

    if nome == "":
        return None, "Informe o nome."

    if prazo == "":
        return None, "Informe o prazo."

    try:
        dias = int(prazo)
    except ValueError:
        return None, "O prazo deve ser um número inteiro."

    if dias < 1 or dias > 14:
        return None, "O prazo deve estar entre 1 e 14 dias."

    dados = {"nome": nome, "dias": dias}
    return dados, None