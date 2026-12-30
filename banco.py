#BANCO DE DADOS - SQLITE

import sqlite3

def inicializar_banco():
    conexao = sqlite3.connect("helpdesk.db")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chamados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solicitante TEXT NOT NULL,
            problema TEXT NOT NULL,
            prioridade TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conexao.commit()
    conexao.close()

def inserir_chamado(solicitante, problema, prioridade, status):
    conexao = sqlite3.connect("helpdesk.db")
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO chamados (solicitante, problema, prioridade, status)
        VALUES(?, ?, ?, ?)
    """, (solicitante, problema, prioridade, status))

    id_chamado = cursor.lastrowid

    conexao.commit()
    conexao.close()

    return id_chamado

def buscar_chamados():
    conexao = sqlite3.connect("helpdesk.db")
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM chamados")

    chamados = cursor.fetchall()

    conexao.close()

    return chamados