import tkinter as tk
from tkinter import ttk, messagebox
from utils import centralizar, criar_link


janela_auth = None


def abrir_auth(sistema, cursor, conexao, sucesso_login_callback, encerrar_callback):
    global janela_auth

    if janela_auth and janela_auth.winfo_exists():
        janela_auth.lift()
        janela_auth.focus_force()
        return

    janela_auth = tk.Toplevel(sistema)
    janela_auth.title("Login")
    janela_auth.resizable(False, False)
    janela_auth.protocol("WM_DELETE_WINDOW", encerrar_callback)

    centralizar(janela_auth, 360, 280)

    tela_login(cursor, conexao, sucesso_login_callback)


def limpar_auth():
    global janela_auth

    if janela_auth and janela_auth.winfo_exists():
        for widget in janela_auth.winfo_children():
            widget.destroy()


def tela_login(cursor, conexao, sucesso_login_callback):
    global janela_auth

    if not janela_auth or not janela_auth.winfo_exists():
        return

    limpar_auth()
    janela_auth.title("Login")
    centralizar(janela_auth, 360, 280)

    tk.Label(janela_auth, text="Login", font=("Arial", 14)).pack(pady=10)

    tk.Label(janela_auth, text="Email").pack()
    email = ttk.Entry(janela_auth)
    email.pack(pady=5)

    tk.Label(janela_auth, text="Senha").pack()
    senha = ttk.Entry(janela_auth, show="*")
    senha.pack(pady=5)

    criar_link(
        janela_auth,
        "Não tem uma conta? Cadastre-se",
        lambda: tela_cadastro(cursor, conexao, sucesso_login_callback)
    )

    ttk.Button(
        janela_auth,
        text="Entrar",
        command=lambda: fazer_login(email, senha, cursor, sucesso_login_callback)
    ).pack(pady=10)


def tela_cadastro(cursor, conexao, sucesso_login_callback):
    global janela_auth

    if not janela_auth or not janela_auth.winfo_exists():
        return

    limpar_auth()
    janela_auth.title("Cadastro")
    centralizar(janela_auth, 360, 340)

    tk.Label(janela_auth, text="Cadastro", font=("Arial", 14)).pack(pady=10)

    tk.Label(janela_auth, text="Nome").pack()
    nome = ttk.Entry(janela_auth)
    nome.pack(pady=5)

    tk.Label(janela_auth, text="Email").pack()
    email = ttk.Entry(janela_auth)
    email.pack(pady=5)

    tk.Label(janela_auth, text="Senha").pack()
    senha = ttk.Entry(janela_auth, show="*")
    senha.pack(pady=5)

    criar_link(
        janela_auth,
        "Já tem cadastro? Ir para login",
        lambda: tela_login(cursor, conexao, sucesso_login_callback)
    )

    ttk.Button(
        janela_auth,
        text="Cadastrar",
        command=lambda: cadastrar(nome, email, senha, cursor, conexao, sucesso_login_callback)
    ).pack(pady=10)


def cadastrar(nome, email, senha, cursor, conexao, sucesso_login_callback):
    nome_valor = nome.get().strip()
    email_valor = email.get().strip()
    senha_valor = senha.get().strip()

    if not nome_valor or not email_valor or not senha_valor:
        messagebox.showerror("Erro", "Preencha todos os campos.")
        return

    if len(senha_valor) > 12:
        messagebox.showerror("Erro", "A senha deve ter no máximo 12 caracteres.")
        return

    try:
        cursor.execute(
            "INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)",
            (nome_valor, email_valor, senha_valor)
        )
        conexao.commit()

        messagebox.showinfo("Sucesso", "Cadastro realizado com sucesso.")
        tela_login(cursor, conexao, sucesso_login_callback)

    except Exception as e:
        if "1062" in str(e):
            messagebox.showerror("Erro", "Esse email já está cadastrado.")
        else:
            messagebox.showerror("Erro", f"Erro ao cadastrar: {e}")


def fazer_login(email, senha, cursor, sucesso_login_callback):
    global janela_auth

    email_valor = email.get().strip()
    senha_valor = senha.get().strip()

    if not email_valor or not senha_valor:
        messagebox.showerror("Erro", "Preencha todos os campos.")
        return

    try:
        cursor.execute(
            "SELECT id_usuario, nome, email, senha FROM usuarios WHERE email = %s AND senha = %s",
            (email_valor, senha_valor)
        )

        usuario = cursor.fetchone()

        if usuario:
            messagebox.showinfo("Sucesso", "Login realizado com sucesso.")

            if janela_auth and janela_auth.winfo_exists():
                janela_auth.destroy()
                janela_auth = None

            sucesso_login_callback(usuario)
        else:
            messagebox.showerror("Erro", "Email ou senha inválidos.")

    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao fazer login: {e}")