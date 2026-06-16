import tkinter as tk
from tkinter import ttk, messagebox
from utils import limpar_tela


def pagina_crud_usuarios(sistema, cursor, conexao, usuario_logado, voltar_callback):
    limpar_tela(sistema)

    id_selecionado = {"valor": None}

    tk.Label(
        sistema,
        text=f"CRUD de Usuários - Bem-vindo, {usuario_logado[1]}",
        font=("Arial", 14)
    ).pack(pady=10)

    frame_form = tk.Frame(sistema)
    frame_form.pack(pady=10, padx=20, fill="x")

    tk.Label(frame_form, text="Nome").grid(row=0, column=0, padx=5, pady=5, sticky="w")
    nome_entry = ttk.Entry(frame_form)
    nome_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

    tk.Label(frame_form, text="Email").grid(row=1, column=0, padx=5, pady=5, sticky="w")
    email_entry = ttk.Entry(frame_form)
    email_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

    tk.Label(frame_form, text="Senha").grid(row=2, column=0, padx=5, pady=5, sticky="w")
    senha_entry = ttk.Entry(frame_form, show="*")
    senha_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

    id_label = tk.Label(frame_form, text="Nenhum usuário selecionado", fg="blue")
    id_label.grid(row=3, column=0, columnspan=2, pady=5)

    frame_form.columnconfigure(1, weight=1)

    frame_botoes = tk.Frame(sistema)
    frame_botoes.pack(pady=10)

    frame_tabela = tk.Frame(sistema)
    frame_tabela.pack(fill="both", expand=True, padx=20, pady=10)

    colunas = ("id_usuario", "nome", "email", "senha")
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=10)

    tabela.heading("id_usuario", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("email", text="Email")
    tabela.heading("senha", text="Senha")

    tabela.column("id_usuario", width=70, anchor="center")
    tabela.column("nome", width=180)
    tabela.column("email", width=220)
    tabela.column("senha", width=140)

    tabela.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    def limpar_campos():
        nome_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        senha_entry.delete(0, tk.END)
        id_selecionado["valor"] = None
        id_label.config(text="Nenhum usuário selecionado")

    def listar_usuarios():
        for item in tabela.get_children():
            tabela.delete(item)

        try:
            cursor.execute("SELECT id_usuario, nome, email, senha FROM usuarios ORDER BY id_usuario")
            usuarios = cursor.fetchall()

            for usuario in usuarios:
                tabela.insert("", tk.END, values=usuario)

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao listar usuários: {e}")

    def inserir_usuario():
        nome = nome_entry.get().strip()
        email = email_entry.get().strip()
        senha = senha_entry.get().strip()

        if not nome or not email or not senha:
            messagebox.showerror("Erro", "Preencha todos os campos.")
            return

        if len(senha) > 12:
            messagebox.showerror("Erro", "A senha deve ter no máximo 12 caracteres.")
            return

        try:
            sql = "INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)"
            cursor.execute(sql, (nome, email, senha))
            conexao.commit()

            messagebox.showinfo("Sucesso", "Usuário cadastrado com sucesso.")
            limpar_campos()
            listar_usuarios()

        except Exception as e:
            if "1062" in str(e):
                messagebox.showerror("Erro", "Esse email já está cadastrado.")
            else:
                messagebox.showerror("Erro", f"Erro ao inserir usuário: {e}")

    def selecionar_usuario(event):
        item_selecionado = tabela.focus()
        if not item_selecionado:
            return

        valores = tabela.item(item_selecionado, "values")
        if not valores:
            return

        id_usuario, nome, email, senha = valores

        id_selecionado["valor"] = id_usuario

        nome_entry.delete(0, tk.END)
        nome_entry.insert(0, nome)

        email_entry.delete(0, tk.END)
        email_entry.insert(0, email)

        senha_entry.delete(0, tk.END)
        senha_entry.insert(0, senha)

        id_label.config(text=f"ID selecionado: {id_usuario}")

    def atualizar_usuario():
        id_usuario = id_selecionado["valor"]

        if id_usuario is None:
            messagebox.showerror("Erro", "Selecione um usuário na tabela para editar.")
            return

        nome = nome_entry.get().strip()
        email = email_entry.get().strip()
        senha = senha_entry.get().strip()

        if not nome or not email or not senha:
            messagebox.showerror("Erro", "Preencha todos os campos.")
            return

        if len(senha) > 12:
            messagebox.showerror("Erro", "A senha deve ter no máximo 12 caracteres.")
            return

        try:
            sql = "UPDATE usuarios SET nome = %s, email = %s, senha = %s WHERE id_usuario = %s"
            cursor.execute(sql, (nome, email, senha, id_usuario))
            conexao.commit()

            messagebox.showinfo("Sucesso", "Usuário atualizado com sucesso.")
            limpar_campos()
            listar_usuarios()

        except Exception as e:
            if "1062" in str(e):
                messagebox.showerror("Erro", "Esse email já pertence a outro usuário.")
            else:
                messagebox.showerror("Erro", f"Erro ao atualizar usuário: {e}")

    def excluir_usuario():
        id_usuario = id_selecionado["valor"]

        if id_usuario is None:
            messagebox.showerror("Erro", "Selecione um usuário na tabela para excluir.")
            return

        confirmar = messagebox.askyesno("Confirmação", "Deseja realmente excluir este usuário?")
        if not confirmar:
            return

        try:
            sql = "DELETE FROM usuarios WHERE id_usuario = %s"
            cursor.execute(sql, (id_usuario,))
            conexao.commit()

            messagebox.showinfo("Sucesso", "Usuário excluído com sucesso.")
            limpar_campos()
            listar_usuarios()

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao excluir usuário: {e}")

    ttk.Button(frame_botoes, text="Inserir", command=inserir_usuario).grid(row=0, column=0, padx=5)
    ttk.Button(frame_botoes, text="Atualizar", command=atualizar_usuario).grid(row=0, column=1, padx=5)
    ttk.Button(frame_botoes, text="Excluir", command=excluir_usuario).grid(row=0, column=2, padx=5)
    ttk.Button(frame_botoes, text="Sair", command=lambda: voltar_callback(usuario_logado)).grid(row=0, column=3, padx=5)

    tabela.bind("<<TreeviewSelect>>", selecionar_usuario)

    listar_usuarios()
