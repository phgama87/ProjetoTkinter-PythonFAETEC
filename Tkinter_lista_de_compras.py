import tkinter as tk

dados_produtos = []

def adicionar_produto():
    produto = entrada_produto.get()
    if produto.strip()  != "" and produto not in dados_produtos:
        dados_produtos.append(produto)
        lista_produto.delete(0,tk.END)
        for produto in dados_produtos:
            lista_produto.insert(tk.END, produto)
        entrada_produto.delete(0, tk.END)



janela = tk.Tk()
janela.title("Lista de Compras")


titulo = tk.Label(janela, text="Lista de Compras")
titulo.pack(pady=10)

rotulo_instrucao = tk.Label(janela, text="Insira Itens para a Lista de Compras")
rotulo_instrucao.pack(pady=5)

entrada_produto = tk.Entry(janela, width=40)
entrada_produto.pack(pady=5)

botao_adicionar = tk.Button(janela, text="Adicionar Produto", command=adicionar_produto)
botao_adicionar.pack(pady=10)

label_lista = tk.Label(janela, text="Produtos Cadastrados")
label_lista.pack(pady=5)

lista_produto = tk.Listbox(janela, width=40, height=8)
lista_produto.pack(padx=10, pady=10)












janela.mainloop()
