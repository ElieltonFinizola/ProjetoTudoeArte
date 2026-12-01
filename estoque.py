
from produtos import produtos


def consultar_estoque():
    print("\n--- CONTROLE DE ESTOQUE ---")

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    valor_total = 0

    for produto in produtos:
        valor = produto["custo"] * produto["estoque"]
        valor_total += valor

        print("-" * 45)
        print("Código:", produto["codigo"])
        print("Produto:", produto["nome"])
        print("Quantidade:", produto["estoque"])
        print(f"Valor em estoque: R$ {valor:.2f}")

        if produto["estoque"] == 0:
            print("Situação: SEM ESTOQUE")
        elif produto["estoque"] <= 5:
            print("Situação: ESTOQUE BAIXO")
        else:
            print("Situação: ESTOQUE NORMAL")

    print("-" * 45)
    print(f"Valor total do estoque: R$ {valor_total:.2f}")


def repor_estoque():
    print("\n--- REPOSIÇÃO DE ESTOQUE ---")

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    codigo = input("Informe o código do produto: ").strip()

    for produto in produtos:
        if produto["codigo"] == codigo:

            print("Produto:", produto["nome"])
            print("Estoque atual:", produto["estoque"])

            try:
                quantidade = int(
                    input("Quantidade para adicionar: ")
                )
            except ValueError:
                print("Informe uma quantidade válida!")
                return

            if quantidade <= 0:
                print("A quantidade deve ser maior que zero!")
                return

            produto["estoque"] += quantidade

            print("Estoque atualizado com sucesso!")
            print("Novo estoque:", produto["estoque"])
            return

    print("Produto não encontrado!")


def estoque_baixo():
    print("\n--- PRODUTOS COM ESTOQUE BAIXO ---")

    encontrou = False

    for produto in produtos:
        if produto["estoque"] <= 5:
            print("-" * 45)
            print("Código:", produto["codigo"])
            print("Produto:", produto["nome"])
            print("Quantidade:", produto["estoque"])
            encontrou = True

    if not encontrou:
        print("Nenhum produto com estoque baixo.")


def menu_estoque():
    while True:
        print("\n" + "=" * 45)
        print("          CONTROLE DE ESTOQUE")
        print("=" * 45)
        print("1 - Consultar estoque")
        print("2 - Repor estoque")
        print("3 - Produtos com estoque baixo")
        print("0 - Voltar ao menu principal")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            consultar_estoque()

        elif opcao == "2":
            repor_estoque()

        elif opcao == "3":
            estoque_baixo()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")
