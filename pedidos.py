
from clientes import clientes
from produtos import produtos

# Lista de pedidos armazenados em memória
pedidos = []


def cadastrar_pedido():
    print("\n--- CADASTRO DE PEDIDOS ---")

    if not clientes:
        print("Cadastre um cliente primeiro!")
        return

    if not produtos:
        print("Cadastre um produto primeiro!")
        return

    print("\nCLIENTES DISPONÍVEIS")

    for cliente in clientes:
        print(cliente["cpf"], "-", cliente["nome"])

    cpf = input("\nInforme o CPF do cliente: ").strip()

    cliente_selecionado = None

    for cliente in clientes:
        if cliente["cpf"] == cpf:
            cliente_selecionado = cliente
            break

    if cliente_selecionado is None:
        print("Cliente não encontrado!")
        return

    print("\nPRODUTOS DISPONÍVEIS")

    for produto in produtos:
        print(
            produto["codigo"],
            "-",
            produto["nome"],
            f"- R$ {produto['venda']:.2f}",
            "- Estoque:",
            produto["estoque"]
        )

    codigo = input("\nInforme o código do produto: ").strip()

    produto_selecionado = None

    for produto in produtos:
        if produto["codigo"] == codigo:
            produto_selecionado = produto
            break

    if produto_selecionado is None:
        print("Produto não encontrado!")
        return

    try:
        quantidade = int(input("Quantidade desejada: "))

    except ValueError:
        print("Informe uma quantidade válida!")
        return

    if quantidade <= 0:
        print("A quantidade deve ser maior que zero!")
        return

    if quantidade > produto_selecionado["estoque"]:
        print("Estoque insuficiente!")
        return

    total = round(
        quantidade * produto_selecionado["venda"], 2
    )

    print(f"Valor total do pedido: R$ {total:.2f}")

    confirmar = input(
        "Confirma o pedido? (S/N): "
    ).strip().upper()

    if confirmar != "S":
        print("Cadastro de pedido cancelado!")
        return

    pedido = {
        "numero": len(pedidos) + 1,
        "cpf": cpf,
        "cliente": cliente_selecionado["nome"],
        "codigo": codigo,
        "produto": produto_selecionado["nome"],
        "quantidade": quantidade,
        "preco_unitario": produto_selecionado["venda"],
        "custo_unitario": produto_selecionado["custo"],
        "total": total,
        "status": "Confirmado"
    }

    pedidos.append(pedido)

    produto_selecionado["estoque"] -= quantidade

    print("Pedido cadastrado com sucesso!")
    print("Estoque atualizado automaticamente!")


def listar_pedidos():
    print("\n--- PEDIDOS CADASTRADOS ---")

    if not pedidos:
        print("Nenhum pedido cadastrado.")
        return

    for pedido in pedidos:
        print("-" * 45)
        print("Número:", pedido["numero"])
        print("Cliente:", pedido["cliente"])
        print("CPF:", pedido["cpf"])
        print("Produto:", pedido["produto"])
        print("Quantidade:", pedido["quantidade"])
        print(f"Total: R$ {pedido['total']:.2f}")
        print("Status:", pedido["status"])

    print("-" * 45)


def menu_pedidos():
    while True:
        print("\n" + "=" * 45)
        print("       GERENCIAMENTO DE PEDIDOS")
        print("=" * 45)
        print("1 - Cadastrar pedido")
        print("2 - Consultar pedidos")
        print("0 - Voltar ao menu principal")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            cadastrar_pedido()

        elif opcao == "2":
            listar_pedidos()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")
