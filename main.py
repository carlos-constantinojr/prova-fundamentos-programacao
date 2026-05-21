#=== SISTEMA DE VENDAS ===
# 4.6 Variáveis para acumular os dados das vendas

def sistema_de_vendas():
    total_vendas_realizadas = 0
    total_valor_bruto = 0
    total_descontos_concedidos = 0.0
    total_liquido_vendido = 0.0


while True:
    print("\n--- SISTEMA DE VENDAS---")
    print("1. Registrar venda")
    print("2. Ver resumo parcial")
    print("3. Encerrar sistema")

    opção = input("Escolha uma opção: ")

    if opção == "1":
        #Solicita os dados do produto
        nome = input("Nome do produto: ")
        valor = float(input("Valor unitário: R$ "))
        quantidade = int(input("Quantidade: "))

        #Calcula o subtotal deste item
        valor_bruto = valor * quantidade

        print(f"{nome} adicionado com sucesso! Subtotal: R$ {valor_bruto:.2f}")

        #Definição de percentual de desconto
        if valor_bruto >= 1000.00:
            desconto_percentual = 0.15
            valor_desconto = valor * desconto_percentual
            valor_final = valor_bruto - valor_desconto
        elif valor_bruto >= 500.00:
            desconto_percentual = 0.10
            valor_desconto = valor * desconto_percentual
            valor_final = valor_bruto - valor_desconto
        elif valor_bruto >= 100.00:
            desconto_percentual = 0.05
            valor_desconto = valor * desconto_percentual
            valor_final = valor_bruto - valor_desconto
        else:
            desconto_percentual = 0
            valor_final = valor_bruto

            valor_desconto = valor_bruto * (percentual_desconto / 100)
            valor_final = valor_bruto - valor_desconto

            # Atualizando os acumuladores (4.6)
            total_vendas_realizadas += 1
            total_bruto_vendido += valor_bruto
            total_descontos_concedidos += valor_desconto
            total_liquido_vendido += valor_final

            # Exibindo os resultados da venda atual
            print(f"\nValor bruto da venda: R$ {valor_bruto:.2f}")
            print(f"Desconto aplicado: {percentual_desconto}%")
            print(f"Valor do desconto: R$ {valor_desconto:.2f}")
            print(f"Valor final da venda: R$ {valor_final:.2f}")

    elif opção == '2':

        # 4.7 Ver resumo parcial
        print("\n=== RESUMO PARCIAL ===")
        if total_vendas_realizadas == 0:
            print("Nenhuma venda registrada até o momento.")
        else:
            print(f"Total de vendas realizadas: {total_vendas_realizadas}")
            print(f"Total bruto vendido: R$ {total_bruto_vendido:.2f}")
            print(f"Total de descontos concedidos: R$ {total_descontos_concedidos:.2f}")
            print(f"Total líquido vendido: R$ {total_liquido_vendido:.2f}")

    elif opção == '3':
        # 4.8 Encerrar sistema
        print("\n=== RESUMO FINAL ===")
        print(f"Total de vendas realizadas: {total_vendas_realizadas}")
        print(f"Total bruto vendido: R$ {total_bruto_vendido:.2f}")
        print(f"Total de descontos concedidos: R$ {total_descontos_concedidos:.2f}")
        print(f"Total líquido vendido: R$ {total_liquido_vendido:.2f}")
        print("\nSistema encerrado.")
        break  # Critério de parada do sistema

    else:
        print("\nOpção inválida! Por favor, escolha 1, 2 ou 3.")

















































