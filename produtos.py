
import math

# Lista de produtos armazenados em memória
produtos = []


# Função auxiliar para validar preços e estoque
def validar_valores(custo, venda, estoque):

    if not math.isfinite(custo) or not math.isfinite(venda):
        print("Informe preços válidos!")
        return False

    if custo <= 0 or venda <= 0:
        print("Os preços devem ser maiores que zero!")
        return False

    if venda < custo:
        print("O preço de venda não pode ser menor que o custo!")
        return False

    if estoque < 0:
        print("O estoque não pode ser negativo!")
        return False

    return True


# CREATE - Cadastrar produto
def cadastrar_produto():
    print("\n--- CADASTRO DE PRODUTOS ---")

    codigo = input("Código do produto: ").strip()
    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria: ").strip()

    if not codigo or not nome or not categoria:
        print("Todos os campos são obrigatórios!")
        return

    for produto in produtos:
        if produto["codigo"] == codigo:
            print("Código já cadastrado!")
            return

    try:
        custo = float(input("Preço de custo: R$ ").replace(",", "."))
        venda = float(input("Preço de venda: R$ ").replace(",", "."))
        estoque = int(input("Quantidade em estoque: "))

    except ValueError:
        print("Informe valores numéricos válidos!")
        return

    if not validar_valores(custo, venda, estoque):
        return

    produto = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "custo": custo,
        "venda": venda,
        "estoque": estoque
    }

    produtos.append(produto)

    print("Produto cadastrado com sucesso!")


# READ - Consultar produtos
def listar_produtos():
    print("\n--- PRODUTOS CADASTRADOS ---")

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos:
        print("-" * 45)
        print("Código:", produto["codigo"])
        print("Nome:", produto["nome"])
        print("Categoria:", produto["categoria"])
        print(f"Preço de custo: R$ {produto['custo']:.2f}")
        print(f"Preço de venda: R$ {produto['venda']:.2f}")
        print("Estoque:", produto["estoque"])

        lucro = produto["venda"] - produto["custo"]

        print(f"Lucro bruto unitário: R$ {lucro:.2f}")

    print("-" * 45)


# UPDATE - Alterar produto
def alterar_produto():
    print("\n--- ALTERAÇÃO DE PRODUTO ---")

    codigo = input("Informe o código do produto: ").strip()

    for produto in produtos:
        if produto["codigo"] == codigo:

            print("Produto encontrado:", produto["nome"])

            nome = input("Novo nome: ").strip()
            categoria = input("Nova categoria: ").strip()

            if not nome or not categoria:
                print("Todos os campos são obrigatórios!")
                return

            try:
                custo = float(input("Novo preço de custo: R$ ").replace(",", "."))
                venda = float(input("Novo preço de venda: R$ ").replace(",", "."))
                estoque = int(input("Nova quantidade em estoque: "))

            except ValueError:
                print("Informe valores numéricos válidos!")
                return

            if not validar_valores(custo, venda, estoque):
                return

            produto["nome"] = nome
            produto["categoria"] = categoria
            produto["custo"] = custo
            produto["venda"] = venda
            produto["estoque"] = estoque

            print("Produto atualizado com sucesso!")
            return

    print("Produto não encontrado!")


# DELETE - Excluir produto

def excluir_produto():
    from pedidos import pedidos

    print("\n--- EXCLUSÃO DE PRODUTO ---")

    codigo = input("Informe o código do produto: ").strip()

    for produto in produtos:
        if produto["codigo"] == codigo:

            for pedido in pedidos:
                if pedido["codigo"] == codigo:
                    print("Não é possível excluir este produto!")
                    print("Existem pedidos vinculados ao produto.")
                    return

            print("Produto encontrado:", produto["nome"])

            confirmar = input(
                "Confirma a exclusão? (S/N): "
            ).strip().upper()

            if confirmar == "S":
                produtos.remove(produto)
                print("Produto excluído com sucesso!")
            else:
                print("Exclusão cancelada!")

            return

    print("Produto não encontrado!")



# Menu de gerenciamento de produtos
def menu_produtos():
    while True:
        print("\n" + "=" * 45)
        print("       GERENCIAMENTO DE PRODUTOS")
        print("=" * 45)
        print("1 - Cadastrar produto")
        print("2 - Consultar produtos")
        print("3 - Alterar produto")
        print("4 - Excluir produto")
        print("0 - Voltar ao menu principal")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            cadastrar_produto()

        elif opcao == "2":
            listar_produtos()

        elif opcao == "3":
            alterar_produto()

        elif opcao == "4":
            excluir_produto()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")
