
from clientes import menu_clientes
from produtos import menu_produtos
from pedidos import menu_pedidos
from estoque import menu_estoque
from relatorios import relatorio_vendas


def menu_principal():
    while True:
        print("\n" + "=" * 50)
        print("                  TUDOEARTE")
        print("    Sistema de Gerenciamento de Personalizados")
        print("=" * 50)

        print("\nMENU PRINCIPAL")
        print("1 - Gerenciar clientes")
        print("2 - Gerenciar produtos")
        print("3 - Gerenciar pedidos")
        print("4 - Controle de estoque")
        print("5 - Relatório de vendas")
        print("6 - Sobre o sistema")
        print("0 - Sair")
        print("=" * 50)

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            menu_clientes()

        elif opcao == "2":
            menu_produtos()

        elif opcao == "3":
            menu_pedidos()

        elif opcao == "4":
            menu_estoque()

        elif opcao == "5":
            relatorio_vendas()

        elif opcao == "6":
            print("\n--- SOBRE O SISTEMA ---")
            print("Sistema: TudoeArte")
            print("Versão: 1.0")
            print("Disciplina: Coding")
            print("Curso: Análise e Desenvolvimento de Sistemas")
            print("Linguagem: Python")
            print("Armazenamento: Listas em memória")

        elif opcao == "0":
            print("Obrigado por utilizar o sistema TudoeArte!")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu_principal()
