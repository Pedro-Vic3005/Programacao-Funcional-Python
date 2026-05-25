from functools import reduce
from input import gastos_exemplo as ge
gastos = ge

def informar_gasto(gastos):
    return gastos + [solicitar_informacoes()]

def solicitar_informacoes():
    descricao = input("Digite a descricao do gasto: ")
    categoria = input("Digite a categoria do gasto: ")
    valor = float(input("Digite o valor do gasto: "))
    return {'descricao': descricao, 'categoria': categoria, 'valor': valor}

def gerar_historico(gastos):
    print("Historico de Gastos:")
    return exibir_informacao(gastos)

def exibir_informacao(lista):
    return reduce(lambda _,g: print(f"Descricao: {g['descricao']}, Categoria: {g['categoria']}, Valor: {g['valor']}"), lista, None)

def maior_gasto(gastos):
    maior_valor = max(map(lambda v: v['valor'],gastos))
    maiores_itens = list(filter(lambda v: v['valor'] == maior_valor, gastos))
    return exibir_informacao(maiores_itens)

def calculo_media (valor,size):
    return valor/size

def gasto_medio(gastos):
    tamanho = len(gastos)
    if tamanho!=0:
        return exibir_gasto_medio(calculo_media(reduce(lambda x,y: x+y['valor'],gastos,0),tamanho),"Gastos")
    else:
        return print("Voce nao possui gastos!")

def exibir_gasto_medio(gm,local):
    return print(f"Seu gasto medio em {local}: R${gm:.2f}")

def gastos_por_categoria(gastos,categoria):
    categoria_unica = list(filter(lambda c: c['categoria'] == categoria, gastos))
    
    return (
        print(f"Todos os gastos com a categoria {categoria}:")
        or exibir_informacao(categoria_unica)
        or exibir_gasto_medio(calculo_media(reduce(lambda x,y:x+y['valor'],categoria_unica,0),len(categoria_unica)),categoria)
    )

def todas_as_categorias(gastos):
    categorias = set(map(lambda c: c['categoria'],gastos))
    print(f"\nExibindo todas as categorias: ")
    return exibir_categorias(categorias)
    
def exibir_categorias(categorias):
    return reduce(lambda _, c: print(f"->{c}"),categorias,None)

def apresentar_menu(gastos):
    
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
        gastos = informar_gasto(gastos)
    elif opcao == 2:
        gerar_historico(gastos)
    elif opcao == 3:
        maior_gasto(gastos)
    elif opcao == 4:
        gasto_medio(gastos)
    elif opcao == 5:
        categoria = input("\nDigite a categoria desejada: ")
        gastos_por_categoria(gastos,categoria)
    elif opcao == 6:
        todas_as_categorias(gastos)
    elif opcao == 0:
        return False,gastos
    
    return True,gastos

menu=True
while(menu==True):
    menu,gastos=apresentar_menu(gastos)
