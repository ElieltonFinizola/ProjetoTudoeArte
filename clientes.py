
# Lista de clientes armazenados em memória
clientes = []


def cadastrar_cliente():
    print("\n--- CADASTRO DE CLIENTES ---")

    nome = input("Nome completo: ").strip()
    cpf = input("CPF: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome or not cpf or not telefone:
        print("Todos os campos são obrigatórios!")
        return

    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF deve conter 11 números!")
        return

    for cliente in clientes:
        if cliente["cpf"] == cpf:
            print("CPF já cadastrado!")
            return

    cliente = {
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone
    }

    clientes.append(cliente)

    print("Cliente cadastrado com sucesso!")


def listar_clientes():
    print("\n--- CLIENTES CADASTRADOS ---")

    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    for cliente in clientes:
        print("-" * 40)
        print("Nome:", cliente["nome"])
        print("CPF:", cliente["cpf"])
        print("Telefone:", cliente["telefone"])

    print("-" * 40)


def menu_clientes():
    while True:
        print("\n" + "=" * 45)
        print("       GERENCIAMENTO DE CLIENTES")
        print("=" * 45)
        print("1 - Cadastrar cliente")
        print("2 - Consultar clientes")
        print("0 - Voltar ao menu principal")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            cadastrar_cliente()

        elif opcao == "2":
            listar_clientes()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")
