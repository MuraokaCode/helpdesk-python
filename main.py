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
        "status": "Pendente"
}

chamados.append(chamado)

chamado = {
        "id": 3,
        "solicitante": "Yasmin Rafaeli",
        "problema": "Mouse não liga",
        "prioridade": "Média",
        "status": "Aberto"
}

chamados.append(chamado)

for chamado in chamados:

    if chamado["status"] == "Aberto":
        print("=-=-=-=-=-=-=-=-=-=-=-=--")
        print(chamado["id"])
        print(chamado["solicitante"])
        print(chamado["problema"])
        print(chamado["status"])
        print("=-=-=-=-=-=-=-=-=-=-=-=--")