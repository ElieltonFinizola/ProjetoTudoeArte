
# Lista para armazenar os clientes em memória
clientes = []


# CREATE - Cadastrar cliente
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


# READ - Consultar clientes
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


# UPDATE - Alterar cliente
def alterar_cliente():
    print("\n--- ALTERAÇÃO DE CLIENTE ---")

    cpf = input("Informe o CPF do cliente: ").strip()

    for cliente in clientes:
        if cliente["cpf"] == cpf:

            print("Cliente encontrado:", cliente["nome"])

            novo_nome = input("Novo nome: ").strip()
            novo_telefone = input("Novo telefone: ").strip()

            if not novo_nome or not novo_telefone:
                print("Os campos são obrigatórios!")
                return

            cliente["nome"] = novo_nome
            cliente["telefone"] = novo_telefone

            print("Cliente atualizado com sucesso!")
            return

    print("Cliente não encontrado!")


# DELETE - Excluir cliente

def excluir_cliente():
    from pedidos import pedidos

    print("\n--- EXCLUSÃO DE CLIENTE ---")

    cpf = input("Informe o CPF do cliente: ").strip()

    for cliente in clientes:
        if cliente["cpf"] == cpf:

            for pedido in pedidos:
                if pedido["cpf"] == cpf:
                    print("Não é possível excluir este cliente!")
                    print("Existem pedidos vinculados ao cliente.")
                    return

            print("Cliente encontrado:", cliente["nome"])

            confirmar = input(
                "Confirma a exclusão? (S/N): "
            ).strip().upper()

            if confirmar == "S":
                clientes.remove(cliente)
                print("Cliente excluído com sucesso!")
            else:
                print("Exclusão cancelada!")

            return

    print("Cliente não encontrado!")



# Menu de gerenciamento de clientes
def menu_clientes():
    while True:
        print("\n" + "=" * 45)
        print("       GERENCIAMENTO DE CLIENTES")
        print("=" * 45)
        print("1 - Cadastrar cliente")
        print("2 - Consultar clientes")
        print("3 - Alterar cliente")
        print("4 - Excluir cliente")
        print("0 - Voltar ao menu principal")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            cadastrar_cliente()

        elif opcao == "2":
            listar_clientes()

        elif opcao == "3":
            alterar_cliente()

        elif opcao == "4":
            excluir_cliente()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")
