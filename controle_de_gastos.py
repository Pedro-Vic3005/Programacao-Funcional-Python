from functools import reduce
from input import gastos_exemplo as ge
gastos = []

def informar_gasto():
    descricao = input("Digite a descricao do gasto: ")
    categoria = input("Digite a categoria do gasto: ")
    valor = float(input("Digite o valor do gasto: "))
    gastos.append({'descricao': descricao, 'categoria': categoria, 'valor': valor})

def gerar_relatorio():
    print("Relatorio de Gastos:")
    for g in gastos:
        print(f"Descricao: {g['descricao']}, Categoria: {g['categoria']}, Valor: {g['valor']}")

def exibir_maior_gasto():
    maior_gasto = max(map(lambda v: v['valor'],gastos))
    maiores_itens = list(filter(lambda v: v['valor'] == maior_gasto, gastos))
    for i in maiores_itens:
        print(f"Descricao: {i['descricao']}, Categoria: {i['categoria']}, Valor: {i['valor']}")

def exibir_gasto_medio():
    tamanho = len(gastos)
    if tamanho!=0:
        total_gastos = reduce(lambda x,y: x+y['valor'],gastos,0)
        gasto_medio = total_gastos/tamanho
        print(f"Seu Gasto medio e de: R${gasto_medio:.2f}")
    else:
        print("Voce nao possui gastos!")

def exibir_gastos_por_categoria(categoria):
    categoria_unica = list(filter(lambda c: c['categoria'] == categoria, gastos))
    print(f"Todos os gastos com a categoria {categoria}:")
    for c in categoria_unica:
        print(f"Descricao: {c['descricao']} , Valor: {c['valor']}")
    media_catelgoria_unica = reduce(lambda x,y:x+y['valor'],categoria_unica,0)/len(categoria_unica)
    print(f"Media de Gastos da categoria {categoria}: R${media_catelgoria_unica:.2f}")

def exibir_todas_as_categorias():
    categorias = set(map(lambda c: c['categoria'],gastos))
    print(f"\nExibindo todas as categorias: ")
    for c in categorias:
        print(f"->{c}")
    

def apresentar_menu():
    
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
        informar_gasto()
    elif opcao == 2:
        gerar_relatorio()
    elif opcao == 3:
        exibir_maior_gasto()
    elif opcao == 4:
        exibir_gasto_medio()
    elif opcao == 5:
        categoria = input("\nDigite a categoria desejada: ")
        exibir_gastos_por_categoria(categoria)
    elif opcao == 6:
        exibir_todas_as_categorias()
    elif opcao == 0:
        return False
    
    return True

menu=True
while(menu==True):
    menu=apresentar_menu()
