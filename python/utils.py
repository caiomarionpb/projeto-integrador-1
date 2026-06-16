import tkinter as tk


def centralizar(janela, largura, altura):
    janela.update_idletasks()

    largura_tela = janela.winfo_screenwidth()
    altura_tela = janela.winfo_screenheight()

    x = (largura_tela // 2) - (largura // 2)
    y = (altura_tela // 2) - (altura // 2)

    janela.geometry(f"{largura}x{altura}+{x}+{y}")


def limpar_tela(janela, largura=900, altura=600):
    for widget in janela.winfo_children():
        widget.destroy()

    centralizar(janela, largura, altura)


def criar_link(parent, texto, comando):
    link = tk.Label(parent, text=texto, fg="blue", cursor="hand2")
    link.pack(pady=5)
    link.bind("<Button-1>", lambda event: comando())
    return link