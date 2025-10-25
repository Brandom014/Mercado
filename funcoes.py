import sqlite3
import streamlit as st
#nome do banco de dados
BANCO_DE_DADOS = "produtos.db"

#funçao para conectar e criar a tabela de produtos
def conectar_bd():
    conexao = sqlite3.connect(BANCO_DE_DADOS)
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL
        )       
    ''')
    conexao.commit()
    return conexao, cursor
"""
#função para validar o nome de um produto
def validar_nome_produto():
    while True:
        nome = input("Digte o nome do produto: ").strip()
        if len(nome) >= 3:
            return nome
        else:
            print("Nome inválido. Deve ter pelo menos 3 caracteres.")


#função de validar o preço do produto
def validar_preco():
    while True:
        try:
            preco = float(input("Digite o preço do produto (ex: 19.99): "))
            if preco >=0:
                return preco
            else:
                print("O preço não pode ser negativo.")
        except ValueError:
            print("Erro: Digite um número valido.")


#função de validar o estoque do produto
def validar_estoque():
    while True:
        try:
            estoque = int(input("Digite a quantidade em estoque: "))
            if estoque >= 0:
                return estoque
            else:
                print("O estoque não pode ser negativo.")
        except ValueError:
            print("Erro: Digite um número inteiro.")
"""
#função de cadastrar produto
def cadastrar_produto(nome, preco, estoque):
    conexao, cursor = conectar_bd()
    cursor.execute("INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
        (nome, preco, estoque))
    conexao.commit()
    conexao.close()
    st.success("Produto cadastrado com sucesso!")


#função de exibir todos os produtos
def exibir_produtos():
    conexao, cursor = conectar_bd()
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()
    conexao.close()
    if not produtos:
        st.write("Nenhum produto cadastrado")
        return
    for produto in produtos:
        st.write(f"ID: {produto[0]}")
        st.write(f"Nome: {produto[1]}")
        st.write(f"Preço: R${produto[2]}")
        st.write(f"Estoque: {produto[3]}")
        st.write(f"-" * 30)


#função de atualizar algum produto
def atualizar_produto(id_produto, nome, preco, estoque):
    conexao, cursor = conectar_bd() 
    cursor.execute("SELECT id FROM produtos WHERE id = ?", (id_produto,))         
    if cursor.fetchone():
        cursor.execute("UPDATE produtos SET nome = ?, preco = ?, estoque = ? WHERE id = ?",
            (nome, preco, estoque, id_produto,))
        conexao.commit()
        st.success("Produto atualizado com sucesso!")
    else:
        st.write("Algo deu errado. Tente novamente.")
    conexao.close()


#função deletar produto
def deletar_produto(id_produto):
    conexao, cursor = conectar_bd()
    try:
            cursor.execute("SELECT id FROM produtos WHERE id = ?", (id_produto))
            if cursor.fetchone():
                cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto))
                conexao.commit()
                st.success("Produto deletado com sucesso!")
            else:
                st.write("ID inválido. Tente novamente.")
    except ValueError:
            st.write("Erro: Digite um número válido.")
    conexao.close()

