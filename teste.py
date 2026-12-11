from processamento import validar_emprestimo

testes = [
    (" Ana ", " 7 "),
    ("   ", "7"),
    ("Ana", ""),
    ("Ana", "cinco"),
    ("Ana", "0"),
    ("Ana", "15"),
    ("Ana", "14"),
    ("Carlos", "15")
]

for nome, prazo in testes:
    dados, mensagem = validar_emprestimo(nome, prazo)
    print(f"Entrada: ({nome!r}, {prazo!r}) -> Dados: {dados} | Mensagem: {mensagem}")


#RESPOSTAS
#Por que "cinco" e "15" são rejeitados em etapas diferentes?

#"cinco": É exigido um número para fazer cálculos, mas o usuário digitou uma palavra ao tentar converter o texto "cinco" em um número, o programa trava e dá erro logo no começo, ele nem chega a verificar se o prazo está dentro do permitido, pois não entendeu o que foi digitado.
#"15":o usuário digitou um número válido, então o sistema consegue entendê-lo e convertê-lo perfeitamente. mas o programa checa as regras da biblioteca e barra o pedido porque o empréstimo máximo permitido é de 14 dias "15 passa dos 14 dias".
