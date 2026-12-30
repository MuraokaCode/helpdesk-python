
#PROJETO DE BRYAN MURAOKA MONTEIRO#
#----------CRIAÇÃO DO HELPDESK----------"


#Adicionando Banco de Dados

from banco import inicializar_banco, inserir_chamado, buscar_chamados

inicializar_banco()

chamados = []

chamado = {
    "id": 1,
    "solicitante": "Carlos",
    "problema": "Internet indisponível",
    "prioridade": "Alta",
    "status": "Pendente"
}

chamados.append(chamado)

chamado = {
        "id": 2,
        "solicitante": "Bryan",
        "problema": "Teclado Falhando",
        "prioridade": "Média",
        "status": "Aberto"
}

chamados.append(chamado)

chamado = {
        "id": 3,
        "solicitante": "Yasmin Rafaeli",
        "problema": "Mouse não liga",
        "prioridade": "Média",
        "status": "Pendente"
}

chamados.append(chamado)

#--------------------------------------BASE DOS TICKETS----------------------------------------------#

#id_busca = int(input("Digite o ID do chamado: "))

#encontrado = False

#for chamado in chamados:
    #if chamado["id"] == id_busca:
        #chamado["status"] = "Resolvido"
        #encontrado = True

#if encontrado == False:
    #print("Chamado não encontrado!")
    #exit()

#for chamado in chamados:
    #if chamado["status"] == "Pendente":
        #print("ID:", chamado["id"])
        #print("Solicitante:", chamado["solicitante"])
        #print("Problema:", chamado["problema"])
        #print("Status:", chamado["status"])
        #print("--------------------")



#----------CRIAÇÃO MENU HELPDESK----------#

#Categorias de prioridade

categorias = {
    "1": {"problema": "Internet indisponível", "prioridade": "Alta"},
    "2": {"problema": "Computador não liga", "prioridade": "Alta"},
    "3": {"problema": "Teclado falhando", "prioridade": "Média"},
    "4": {"problema": "Mouse não funciona", "prioridade": "Baixa"}

}

#Menu de opções

def listar_chamados():
    chamados = buscar_chamados()

    for chamado in chamados:
        print("ID:", chamado[0])
        print("Solicitante:", chamado[1])
        print("Problema:", chamado[2])
        print("Prioridade:", chamado[3])
        print("Status:", chamado[4])
        print("--------------------")

def listar_pendentes():
    for chamado in chamados:
        if chamado["status"] == "Pendente":
            print("ID:", chamado["id"])
            print("Solicitante:", chamado["solicitante"])
            print("Problema:", chamado["problema"])
            print("Status:", chamado["status"])
            print("--------------------")

def resolver_chamado():
    try:
        id_busca = int(input("Digite o ID do chamado: "))

    except ValueError:
        print("Você precisa digitar um número válido!")
        return

    encontrado = False

    for chamado in chamados:
        if chamado["id"] == id_busca:
            encontrado = True

            if chamado["status"] == "Fechado":
                print("Não é possível resolver um chamado fechado!")
            elif chamado["status"] == "Resolvido":
                print("Este chamado já foi resolvido!")
            else:
                chamado["status"] = "Resolvido"
                print("Chamado resolvido com sucesso!")

    if encontrado == False:
        print("Chamado não encontrado!")

def cadastrar_chamado():
    solicitante = input("Digite o nome do solicitante: ").strip()
    if solicitante == "":
        print("O nome do solicitante é obrigatório!")
    else:
        print("Nome válido!")
        print("===== CATEGORIAS DE PROBLEMAS =====")

        for codigo, categoria in categorias.items():
            print(codigo, "-", categoria["problema"])
        codigo_categoria = input("Selecione a categoria: ")
        if codigo_categoria not in categorias:
            print("Categoria inválida!")
        else:
            categoria_escolhida = categorias[codigo_categoria]
            problema = categoria_escolhida["problema"]
            prioridade = categoria_escolhida["prioridade"]
            id_chamado = inserir_chamado(solicitante, problema, prioridade, "Aberto")

            novo_chamado = {
                "id": id_chamado,
                "solicitante": solicitante,
                "problema": problema,
                "prioridade": prioridade,
                "status": "Aberto"
            }
            chamados.append(novo_chamado)

            print("Chamado cadastrado com sucesso!")
            print("ID do chamado:", id_chamado)

def fechar_chamado():
    try:
        id_busca = int(input("Digite o ID do chamado que deseja fechar: "))

    except ValueError:
        print("Você precisa digitar um número válido!")
        return

    encontrado = False

    for chamado in chamados:
        if chamado["id"] == id_busca:
            encontrado = True

            if chamado["status"] == "Fechado":
                print("Este chamado já está fechado!")
            elif chamado["status"] != "Resolvido":
                print("Só é possível fechar chamados resolvidos!")
            else:
                chamado["status"] = "Fechado"
                print("Chamado fechado com sucesso!")

    if encontrado == False:
        print("Chamado não encontrado!")

def consultar_por_status():
    print("===== CONSULTAR POR STATUS =====")
    print("1 - Aberto")
    print("2 - Pendente")
    print("3 - Resolvido")
    print("4 - Fechado")

    status_busca = input("Selecione o status: ")

    if status_busca == "1":
        status_busca = "Aberto"
    elif status_busca == "2":
        status_busca = "Pendente"
    elif status_busca == "3":
        status_busca = "Resolvido"
    elif status_busca == "4":
        status_busca = "Fechado"
    else:
        print("Opção inválida!")
        return

    encontrado = False

    for chamado in chamados:
        if chamado["status"] == status_busca:
            encontrado = True
            print("ID:", chamado["id"])
            print("Solicitante:", chamado["solicitante"])
            print("Problema:", chamado["problema"])
            print("Prioridade:", chamado["prioridade"])
            print("Status:", chamado["status"])
            print("--------------------")

    if encontrado == False:
        print("Nenhum chamado encontrado com esse status!")


while True:

    print("========== HELPDESK ==========")
    print("1 - Listar todos os chamados")
    print("2 - Listar chamados pendentes")
    print("3 - Resolver chamado")
    print("4 - Cadastrar novo chamado")
    print("5 - Fechar chamado")
    print("6 - Consultar chamados por status")
    print("7 - Sair")
    print("==============================")

    opcao = input("Selecione uma opção: ")

#Seleção de opções

    if opcao == "1":
        listar_chamados()

    elif opcao == "2":
        listar_pendentes()

    elif opcao == "3":
        resolver_chamado()

    elif opcao == "4":
        cadastrar_chamado()

    elif opcao == "5":
        fechar_chamado()

    elif opcao == "6":
        consultar_por_status()

    elif opcao == "7":
        print("Saindo!")
        break

    else:
        print("Opção inválida!")
