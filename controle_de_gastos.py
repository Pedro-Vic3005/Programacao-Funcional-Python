from functools import reduce
from input import gastos_exemplo as ge
gastos = ge

menu = True
while menu == True:

    print("\n\n==========================================")
    print("||BEM VINDO AO SEU CONTROLADOR DE GASTOS||")
    print("==========================================\n")    
    print("------Selecione a opcao desejada!!--------\n")
    print("(1)-Informar Gasto")
    print("(2)-Gerar Relatorio")
    print("(3)-Exibir maior Gasto")
    print("(4)-Exibir o Gasto medio")
    print("(5)-Exibir Gastos de uma categoria")
    print("(6)-Exibir todas as categorias de Gastos")
    print("(0)-Sair do Gerenciador\n")

    opcao = int(input("Digite a opcao desejada: "))

    if opcao == 1:
        descricao = input("Digite a descricao do gasto: ")
        categoria = input("Digite a categoria do gasto: ")
        valor = float(input("Digite o valor do gasto: "))
        gastos = gastos + [{'descricao': descricao, 'categoria': categoria, 'valor': valor}]

    elif opcao == 2:
        print("Historico de Gastos:")
        list(map(lambda g: print(f"Descricao: {g['descricao']}, Categoria: {g['categoria']}, Valor: {g['valor']}"), gastos))    

    elif opcao == 3:
        maior_valor = max(map(lambda v: v['valor'], gastos))
        maiores_itens = list(filter(lambda v: v['valor'] == maior_valor, gastos))
        list(map(lambda g: print(f"Descricao: {g['descricao']}, Categoria: {g['categoria']}, Valor: {g['valor']}"), maiores_itens))

    elif opcao == 4:
        tamanho = len(gastos)
        if tamanho != 0:
            gasto_medio_valor = reduce(lambda x, y: x + y['valor'], gastos, 0) / tamanho
            print(f"Seu gasto medio em Gastos: R${gasto_medio_valor:.2f}")
        else:
            print("Voce nao possui gastos!")

    elif opcao == 5:
        categoria = input("\nDigite a categoria desejada: ")
        categoria_unica = list(filter(lambda c: c['categoria'] == categoria, gastos))
        tamanho_categoria_unica = len(categoria_unica)
        if (tamanho_categoria_unica==0):
            print("Nenhum gasto encontrado para a categoria", categoria)
        else:
            print(f"Todos os gastos com a categoria {categoria}:")
            list(map(lambda g: print(f"Descricao: {g['descricao']}, Categoria: {g['categoria']}, Valor: {g['valor']}"), categoria_unica))
            gasto_medio_categoria = reduce(lambda x, y: x + y['valor'], categoria_unica, 0) / tamanho_categoria_unica
            print(f"Seu gasto medio em {categoria}: R${gasto_medio_categoria:.2f}")
            gasto_total_categoria = reduce(lambda x, y: x + y['valor'], categoria_unica, 0)
            print(f"Seu gasto total na categoria {categoria}: R${gasto_total_categoria:.2f}")

    elif opcao == 6:
        categorias = set(map(lambda c: c['categoria'], gastos))
        print(f"\nExibindo todas as categorias: ")
        list(map(lambda c: print(f"->{c}"), categorias))

    elif opcao == 0:
        menu = False
