from database import criar_tabela, salvar_venda, listar_vendas
from finance import calcular_lucro

criar_tabela()
while True:
    print("\n===== SISTEMA FINANCEIRO =====")
    print("1 - Cadastrar venda")
    print("2 - Ver Historico")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        produto = input("Nome do produto: ")
        preco_venda = float(input("Preço de venda: ").replace(",", "."))
        valor_recebido = preco_venda
        taxa = float(input("Taxa da plataforma: ").replace(",", "."))
        custo = float(input("Custo do produto: ").replace(",","."))

        salvar_venda(produto, preco_venda, taxa, custo)
        resultado = calcular_lucro(preco_venda, taxa, custo)

        print("\n===== RELATÓRIO =====")
        print(f"Produto: {produto}")
        print(f"Valor recebido: R$ {resultado['valor_recebido']:.2f}")
        print(f"Lucro líquido: R$ {resultado['lucro_liquido']:.2f}")
        print(f"30% anúncios: R$ {resultado['anuncio']:.2f}")
        print(f"Pró-labore: R$ {resultado['pro_labore']:.2f}")

    elif opcao == "2":
        vendas = listar_vendas()

        print("\n===== HISTÓRICO DE VENDAS =====")
        for venda in vendas:
            print(venda)

    elif opcao == "3":
        print("Sistema encerrado.")
        break
    else:
        print("Opcao invalida.")