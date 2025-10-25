import streamlit as st
from funcoes import cadastrar_produto, exibir_produtos, atualizar_produto, deletar_produto

st. title("🏪 - Sistema de Gerenciamento de Produtos")
st.sidebar.header("Menu")

opcao = st.sidebar.radio(
    "Escolha uma opção:",
    ["Cadatrar produto","Exibir todos os produtos","Atualizar produto", "Deletar produto"]
)

if opcao == "Cadatrar produto":
    nome = st.text_input("Digite o nome do produto:")
    preco = st.text_input("Digite o preço do produto:")
    estoque = st.text_input("Digite o estoque do produto:")
    if st.button("Cadastrar"):
        cadastrar_produto(nome, preco, estoque)

elif opcao == "Exibir todos os produtos":
    exibir_produtos()

elif opcao == "Atualizar produto":
    st.write("Atualizar produto")
    id_produto = st.number_input("Digite o ID do produto para atualizar: ", min_value=0, step=1)
    nome = st.text_input("Novo nome do produto:")
    preco = st.text_input("Novo preço do produto:")
    estoque = st.text_input("Novo estoque do produto:")
    if st.button("Atualizar produto"):
        atualizar_produto(id_produto, nome, preco, estoque)

elif opcao == "Deletar produto":
    id_prod = st.text_input("Digite o id do Produto que deseja deletar: ")
    if st.button ("Deletar"):
        deletar_produto(id_prod)