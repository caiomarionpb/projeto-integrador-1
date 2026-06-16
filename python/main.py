import tkinter as tk
from tkinter import ttk
from auth import abrir_auth
from conexao import criar_conexao
from crud_solicitacoes import pagina_solicitacoes
from crud_usuarios import pagina_crud_usuarios
from utils import centralizar, limpar_tela
from consultas import pagina_consultas


conexao = criar_conexao()

if conexao is None:
    print("Erro na conexao com o banco de dados")
    exit()
else:
    cursor = conexao.cursor()


def aplicar_estilo_global():
    sistema.configure(bg="#eef2f7")
    sistema.option_add("*Font", "{Segoe UI} 10")
    sistema.option_add("*Label.Background", "#eef2f7")
    sistema.option_add("*Frame.Background", "#eef2f7")

    style = ttk.Style(sistema)
    try:
        style.theme_use("clam")
    except Exception:
        pass

    style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(10, 6))
    style.configure("TEntry", padding=4)
    style.configure("TCombobox", padding=4)
    style.configure("Treeview", rowheight=25, font=("Segoe UI", 10))
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
    style.configure("Choice.TButton", font=("Segoe UI", 10, "bold"), padding=(12, 8))
    style.configure("Session.TButton", font=("Segoe UI", 10), padding=(10, 6))


def encerrar_programa():
    try:
        if conexao.is_connected():
            cursor.close()
            conexao.close()
    except Exception:
        pass

    sistema.destroy()


def pagina_estatisticas(usuario_logado):
    limpar_tela(sistema)

    frame_principal = tk.Frame(sistema, bg="#eef2f7")
    frame_principal.pack(fill="both", expand=True, padx=24, pady=24)

    tk.Label(
        frame_principal,
        text="Modulo de Estatisticas",
        font=("Segoe UI", 14, "bold"),
    ).pack(anchor="w", pady=(0, 12))

    card_manutencao = tk.Frame(frame_principal, bg="#f8faff", bd=1, relief="solid", padx=18, pady=16)
    card_manutencao.pack(fill="x")

    tk.Label(
        card_manutencao,
        text="Tela em manutencao",
        font=("Segoe UI", 12, "bold"),
        bg="#f8faff",
        fg="#22384d",
    ).pack(anchor="w")

    tk.Label(
        card_manutencao,
        text="As estatisticas ainda serao desenvolvidas em uma proxima versao.",
        bg="#f8faff",
        fg="#4a5c6d",
    ).pack(anchor="w", pady=(8, 0))

    frame_botoes = tk.Frame(frame_principal, bg="#eef2f7")
    frame_botoes.pack(fill="x", pady=(16, 0))

    ttk.Button(frame_botoes, text="Voltar", command=lambda: tela_escolha(usuario_logado)).pack(side="right")


def tela_escolha(usuario_logado):
    limpar_tela(sistema)

    frame_principal = tk.Frame(sistema, bg="#eef2f7")
    frame_principal.pack(fill="both", expand=True, padx=24, pady=24)

    frame_header = tk.Frame(frame_principal, bg="#1f3b57", padx=22, pady=16)
    frame_header.pack(fill="x")

    tk.Label(
        frame_header,
        text="Sistema de Gerenciamento de Solicitacoes Corporativas",
        font=("Segoe UI", 15, "bold"),
        fg="white",
        bg="#1f3b57",
    ).pack(anchor="w")

    tk.Label(
        frame_header,
        text=f"Usuario conectado: {usuario_logado[1]}",
        font=("Segoe UI", 10),
        fg="#d9e6f2",
        bg="#1f3b57",
    ).pack(anchor="w", pady=(6, 0))

    tk.Label(
        frame_principal,
        text="Selecione o modulo que deseja acessar:",
        font=("Segoe UI", 11),
        bg="#eef2f7",
    ).pack(anchor="w", pady=(16, 10))

    frame_cards = tk.Frame(frame_principal, bg="#eef2f7")
    frame_cards.pack(fill="x")

    card_usuarios = tk.Frame(frame_cards, bg="#f8faff", bd=1, relief="solid", padx=16, pady=14)
    card_usuarios.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

    tk.Label(
        card_usuarios,
        text="Modulo de Usuarios",
        font=("Segoe UI", 12, "bold"),
        bg="#f8faff",
        fg="#22384d",
    ).pack(anchor="w")

    tk.Label(
        card_usuarios,
        text="Cadastrar, editar e remover usuarios do sistema.",
        bg="#f8faff",
        fg="#4a5c6d",
    ).pack(anchor="w", pady=(6, 12))

    ttk.Button(
        card_usuarios,
        text="Abrir modulo Usuarios",
        style="Choice.TButton",
        command=lambda: pagina_crud_usuarios(sistema, cursor, conexao, usuario_logado, tela_escolha),
    ).pack(anchor="w")

    card_solicitacoes = tk.Frame(frame_cards, bg="#f8faff", bd=1, relief="solid", padx=16, pady=14)
    card_solicitacoes.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

    tk.Label(
        card_solicitacoes,
        text="Modulo de Solicitacoes",
        font=("Segoe UI", 12, "bold"),
        bg="#f8faff",
        fg="#22384d",
    ).pack(anchor="w")

    tk.Label(
        card_solicitacoes,
        text="Abrir, acompanhar, atualizar status e consultar solicitacoes.",
        bg="#f8faff",
        fg="#4a5c6d",
    ).pack(anchor="w", pady=(6, 12))

    ttk.Button(
        card_solicitacoes,
        text="Abrir modulo Solicitacoes",
        style="Choice.TButton",
        command=lambda: pagina_solicitacoes(sistema, cursor, conexao, usuario_logado, tela_escolha),
    ).pack(anchor="w")

    frame_cards.columnconfigure(0, weight=1)
    frame_cards.columnconfigure(1, weight=1)

    card_estatisticas = tk.Frame(frame_principal, bg="#f8faff", bd=1, relief="solid", padx=16, pady=14)
    card_estatisticas.pack(fill="x", pady=(12, 0))

    tk.Label(
        card_estatisticas,
        text="Modulo de Estatisticas",
        font=("Segoe UI", 12, "bold"),
        bg="#f8faff",
        fg="#22384d",
    ).pack(anchor="w")

    tk.Label(
        card_estatisticas,
        text="Visualizar indicadores gerais de usuarios e solicitacoes.",
        bg="#f8faff",
        fg="#4a5c6d",
    ).pack(anchor="w", pady=(6, 12))

    ttk.Button(
        card_estatisticas,
        text="Abrir Estatisticas",
        style="Choice.TButton",
        command=lambda: pagina_consultas(
            usuario_logado,
            sistema,
            lambda: tela_escolha(usuario_logado),
            cursor,
            conexao,
        ),
    ).pack(anchor="w")

    frame_sessao = tk.Frame(frame_principal, bg="#eef2f7")
    frame_sessao.pack(fill="x", pady=(18, 0))

    ttk.Button(
        frame_sessao,
        text="Trocar Conta",
        style="Session.TButton",
        command=lambda: abrir_auth(sistema, cursor, conexao, tela_escolha, encerrar_programa),
        width=20,
    ).pack(side="left")


sistema = tk.Tk()
sistema.title("SGSC - Elite Motors")
sistema.resizable(False, False)
sistema.protocol("WM_DELETE_WINDOW", encerrar_programa)

aplicar_estilo_global()
centralizar(sistema, 900, 600)

abrir_auth(sistema, cursor, conexao, tela_escolha, encerrar_programa)

sistema.mainloop()
