compras = []  
n = 0

while (n != 6):
    n = int (input("\nMenu da lista: \n\n 1 - Adicionar item \n 2 - Remover item \n 3 - Mostrar lista \n 4 - Ordenar lista \n 5 - Inverter lista \n 6 - Sair \n\n Digite sua escolha: \n"))

    # adicionar item à lista
    if n == 1: 
        add = int(input ("Quantos itens você quer adicionar? \n"))
        i = 0

        while add > i:
         compras.append(input("Digite o nome do item: "))
         i += 1

        print("Lista atualizada:\n", compras)
  
    
    # remover item da lista
    elif n == 2:
        item = input("Digite o nome do item a ser removido: ")

        #verifica se o item digitado existe na lista
        if item in compras:
            compras.remove(item)
            print("Lista atualizada:\n", compras)

        else:
            print("Item não encontrado!")


    # mostrar lista
    elif n == 3:
        print("Sua lista: \n", compras)


    # ordenar lista em ordem alfabética
    elif n == 4:
        compras.sort()
        print("Lista ordenada:\n", compras)

    # inverter ordem da lista
    elif n == 5:
        compras.reverse()
        print("Lista inversa:\n", compras)