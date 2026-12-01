
from pedidos import pedidos


def relatorio_vendas():
    print("\n" + "=" * 50)
    print("           RELATÓRIO DE VENDAS")
    print("                 TUDOEARTE")
    print("=" * 50)

    confirmados = 0
    cancelados = 0
    quantidade_vendida = 0
    faturamento = 0
    custo_total = 0

    for pedido in pedidos:

        if pedido["status"] == "Confirmado":
            confirmados += 1
            quantidade_vendida += pedido["quantidade"]
            faturamento += pedido["total"]

            custo_total += (
                pedido["custo_unitario"]
                * pedido["quantidade"]
            )

        elif pedido["status"] == "Cancelado":
            cancelados += 1

    lucro = faturamento - custo_total

    if faturamento > 0:
        margem = (lucro / faturamento) * 100
    else:
        margem = 0

    print("Total de pedidos:", len(pedidos))
    print("Pedidos confirmados:", confirmados)
    print("Pedidos cancelados:", cancelados)
    print("Quantidade de produtos vendidos:", quantidade_vendida)

    print("-" * 50)

    print(f"Faturamento total: R$ {faturamento:.2f}")
    print(f"Custo das vendas: R$ {custo_total:.2f}")
    print(f"Lucro bruto: R$ {lucro:.2f}")
    print(f"Margem bruta: {margem:.2f}%")

    print("=" * 50)

    input("\nPressione Enter para voltar ao menu...")
