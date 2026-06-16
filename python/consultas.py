import tkinter as tk
from tkinter import ttk, messagebox
from conexao import criar_conexao
from utils import limpar_tela
try:
    from estatisticas import estatisticas_solicitacoes, estatisticas_solicitantes, estatistica_solicitantes_por_tipo
except ImportError:
    estatisticas_solicitacoes = estatisticas_solicitantes = estatistica_solicitantes_por_tipo = None

# -----------------------------------
# CONEXÃO COM O BANCO
# -----------------------------------
conexao = criar_conexao()

if conexao is None:
    print("Erro na conexão com o banco de dados")
    exit()
else:
    cursor = conexao.cursor()


# -----------------------------------
# FUNÇÕES AUXILIARES
# -----------------------------------
def centralizar(janela, w, h):
    janela.update_idletasks()
    largura_tela = janela.winfo_screenwidth()
    altura_tela  = janela.winfo_screenheight()
    x = (largura_tela // 2) - (w // 2)
    y = (altura_tela  // 2) - (h // 2)
    janela.geometry(f"{w}x{h}+{x}+{y}")


# -----------------------------------
# TELA DE CONSULTAS
# -----------------------------------
def pagina_consultas(usuario_logado, sistema, voltar_callback=None, cursor_atual=None, conexao_atual=None):
    global cursor, conexao
    if cursor_atual is not None:
        cursor = cursor_atual
    if conexao_atual is not None:
        conexao = conexao_atual

    if voltar_callback:
        janela = sistema
        limpar_tela(janela, 950, 600)
        janela.title("Consultas")
    else:
        janela = tk.Toplevel(sistema)
        janela.title("Consultas")
        janela.resizable(False, False)
        centralizar(janela, 950, 600)

    frame_header = tk.Frame(janela)
    frame_header.pack(fill="x", padx=20, pady=(10, 5))

    tk.Label(
        frame_header,
        text=f"Consultas - Bem-vindo, {usuario_logado[1]}",
        font=("Arial", 14)
    ).pack(side="left")

    ttk.Button(
        frame_header,
        text="Voltar" if voltar_callback else "Fechar",
        command=voltar_callback or janela.destroy
    ).pack(side="right")

    notebook = ttk.Notebook(janela)
    notebook.pack(fill="both", expand=True, padx=20, pady=5)

    aba_resumo = tk.Frame(notebook, bg="#eef2f7")
    aba_solicitacoes = tk.Frame(notebook)
    aba_solicitantes = tk.Frame(notebook)

    notebook.add(aba_resumo, text="Resumo")
    notebook.add(aba_solicitacoes, text="Listagem de Solicitações")
    notebook.add(aba_solicitantes, text="Listagem de Solicitantes")

    _aba_resumo(aba_resumo)
    _aba_solicitacoes(aba_solicitacoes)
    _aba_solicitantes(aba_solicitantes)


# -----------------------------------
# ABA: RESUMO
# -----------------------------------
def _aba_resumo(aba):
    canvas_resumo = tk.Canvas(aba, bg="#eef2f7", highlightthickness=0)
    scrollbar_resumo = ttk.Scrollbar(aba, orient="vertical", command=canvas_resumo.yview)
    frame_principal = tk.Frame(canvas_resumo, bg="#eef2f7")
    janela_frame = canvas_resumo.create_window((0, 0), window=frame_principal, anchor="nw")

    canvas_resumo.configure(yscrollcommand=scrollbar_resumo.set)
    canvas_resumo.pack(side="left", fill="both", expand=True)
    scrollbar_resumo.pack(side="right", fill="y")

    def atualizar_scroll(_event=None):
        canvas_resumo.configure(scrollregion=canvas_resumo.bbox("all"))

    def ajustar_largura(event):
        canvas_resumo.itemconfigure(janela_frame, width=event.width)

    def rolar_mouse(event):
        canvas_resumo.yview_scroll(int(-1 * (event.delta / 120)), "units")

    frame_principal.bind("<Configure>", atualizar_scroll)
    canvas_resumo.bind("<Configure>", ajustar_largura)
    canvas_resumo.bind("<Enter>", lambda _event: canvas_resumo.bind_all("<MouseWheel>", rolar_mouse))
    canvas_resumo.bind("<Leave>", lambda _event: canvas_resumo.unbind_all("<MouseWheel>"))

    frame_principal.configure(padx=12, pady=12)

    tk.Label(
        frame_principal,
        text="Resumo operacional",
        font=("Segoe UI", 14, "bold"),
        bg="#eef2f7",
        fg="#1f3b57",
    ).pack(anchor="w")

    tk.Label(
        frame_principal,
        text="Indicadores gerais das solicitacoes cadastradas no sistema.",
        bg="#eef2f7",
        fg="#4a5c6d",
    ).pack(anchor="w", pady=(3, 10))

    frame_indicadores = tk.Frame(frame_principal, bg="#eef2f7")
    frame_indicadores.pack(fill="x")

    frame_graficos = tk.Frame(frame_principal, bg="#eef2f7")
    frame_graficos.pack(fill="both", expand=True, pady=(10, 0))
    frame_graficos.columnconfigure(0, weight=1)
    frame_graficos.columnconfigure(1, weight=1)

    def buscar_valor(query, params=None, padrao=0):
        cursor.execute(query, params or ())
        linha = cursor.fetchone()
        if not linha or linha[0] is None:
            return padrao
        return linha[0]

    def buscar_lista(query, params=None):
        cursor.execute(query, params or ())
        return cursor.fetchall()

    def criar_card(parent, titulo, valor, detalhe, coluna, cor="#1f3b57"):
        card = tk.Frame(parent, bg="#f8faff", bd=1, relief="solid", padx=10, pady=9)
        card.grid(row=0, column=coluna, sticky="nsew", padx=(0 if coluna == 0 else 6, 0))
        parent.columnconfigure(coluna, weight=1)

        tk.Label(card, text=titulo, bg="#f8faff", fg="#4a5c6d", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(card, text=str(valor), bg="#f8faff", fg=cor, font=("Segoe UI", 20, "bold")).pack(anchor="w", pady=(2, 0))
        tk.Label(card, text=detalhe, bg="#f8faff", fg="#607384", wraplength=125, justify="left").pack(anchor="w")

    def criar_painel(parent, titulo, row, column):
        painel = tk.Frame(parent, bg="#f8faff", bd=1, relief="solid", padx=12, pady=9)
        painel.grid(row=row, column=column, sticky="nsew", padx=(0, 6) if column == 0 else (6, 0), pady=(0, 8))
        tk.Label(painel, text=titulo, bg="#f8faff", fg="#22384d", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 6))
        return painel

    def desenhar_barras(parent, dados, vazio):
        canvas = tk.Canvas(parent, height=112, bg="#f8faff", highlightthickness=0)
        canvas.pack(fill="x")

        if not dados:
            canvas.create_text(10, 52, text=vazio, anchor="w", fill="#607384", font=("Segoe UI", 10))
            return

        maior = max(total for _, total in dados) or 1
        cores = ["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#17becf"]

        for indice, (rotulo, total) in enumerate(dados[:4]):
            y = 8 + indice * 24
            largura = int((total / maior) * 235)
            canvas.create_text(6, y + 8, text=str(rotulo), anchor="w", fill="#22384d", font=("Segoe UI", 9))
            canvas.create_rectangle(125, y, 125 + largura, y + 16, fill=cores[indice % len(cores)], width=0)
            canvas.create_text(370, y + 8, text=str(total), anchor="e", fill="#22384d", font=("Segoe UI", 9, "bold"))

    def desenhar_ranking(parent, dados):
        tree = ttk.Treeview(parent, columns=("solicitante", "total"), show="headings", height=4)
        tree.heading("solicitante", text="Solicitante")
        tree.heading("total", text="Solicitacoes")
        tree.column("solicitante", width=250)
        tree.column("total", width=90, anchor="center")
        tree.pack(fill="both", expand=True)

        if not dados:
            tree.insert("", tk.END, values=("Nenhum registro encontrado", 0))
            return

        for nome, total in dados:
            tree.insert("", tk.END, values=(nome, total))

    def carregar_estatisticas():
        for frame in (frame_indicadores, frame_graficos):
            for widget in frame.winfo_children():
                widget.destroy()

        try:
            if conexao and conexao.is_connected():
                conexao.commit()

            total = buscar_valor("SELECT COUNT(*) FROM solicitacoes")
            abertas = buscar_valor("SELECT COUNT(*) FROM solicitacoes WHERE `status` = %s", ("Aberta",))
            andamento = buscar_valor("SELECT COUNT(*) FROM solicitacoes WHERE `status` = %s", ("Em andamento",))
            fechadas = buscar_valor("SELECT COUNT(*) FROM solicitacoes WHERE `status` = %s", ("Fechado",))
            solicitantes = buscar_valor("SELECT COUNT(DISTINCT id_usuario) FROM solicitacoes")
            taxa_fechamento = f"{round((fechadas / total) * 100)}%" if total else "0%"

            criar_card(frame_indicadores, "Total", total, "solicitacoes registradas", 0)
            criar_card(frame_indicadores, "Abertas", abertas, "aguardando atendimento", 1, "#c0392b")
            criar_card(frame_indicadores, "Em andamento", andamento, "em tratativa", 2, "#b9770e")
            criar_card(frame_indicadores, "Fechadas", fechadas, f"taxa: {taxa_fechamento}", 3, "#1e8449")
            criar_card(frame_indicadores, "Solicitantes", solicitantes, "usuarios com chamados", 4, "#6c3483")

            dados_status = buscar_lista(
                "SELECT `status`, COUNT(*) FROM solicitacoes GROUP BY `status` ORDER BY COUNT(*) DESC"
            )
            dados_prioridade = buscar_lista(
                "SELECT prioridade, COUNT(*) FROM solicitacoes GROUP BY prioridade ORDER BY COUNT(*) DESC"
            )
            dados_tipo = buscar_lista(
                "SELECT tipo_solicitacao, COUNT(*) FROM solicitacoes GROUP BY tipo_solicitacao ORDER BY COUNT(*) DESC"
            )
            ranking = buscar_lista(
                """
                SELECT u.nome, COUNT(s.id_solicitacoes) AS total
                FROM usuarios u
                JOIN solicitacoes s ON s.id_usuario = u.id_usuario
                GROUP BY u.id_usuario, u.nome
                ORDER BY total DESC, u.nome
                LIMIT 5
                """
            )

            painel_status = criar_painel(frame_graficos, "Solicitacoes por status", 0, 0)
            desenhar_barras(painel_status, dados_status, "Sem solicitacoes cadastradas.")

            painel_prioridade = criar_painel(frame_graficos, "Solicitacoes por prioridade", 0, 1)
            desenhar_barras(painel_prioridade, dados_prioridade, "Sem prioridades cadastradas.")

            painel_tipo = criar_painel(frame_graficos, "Solicitacoes por tipo", 1, 0)
            desenhar_barras(painel_tipo, dados_tipo, "Sem tipos cadastrados.")

            painel_ranking = criar_painel(frame_graficos, "Top solicitantes", 1, 1)
            desenhar_ranking(painel_ranking, ranking)

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao carregar estatisticas: {e}")

    carregar_estatisticas()


# -----------------------------------
# ABA: SOLICITAÇÕES
# -----------------------------------
def _aba_solicitacoes(aba):

    # --- Filtros ---
    frame_filtros = tk.LabelFrame(aba, text="Filtros", padx=10, pady=8)
    frame_filtros.pack(fill="x", padx=10, pady=(10, 5))

    tk.Label(frame_filtros, text="Status:").grid(row=0, column=0, padx=5, sticky="w")
    cb_status = ttk.Combobox(
        frame_filtros,
        values=["Todos", "Aberta", "Em andamento", "Fechado"],
        state="readonly",
        width=15
    )
    cb_status.set("Todos")
    cb_status.grid(row=0, column=1, padx=5)

    tk.Label(frame_filtros, text="Prioridade:").grid(row=0, column=2, padx=5, sticky="w")
    cb_prioridade = ttk.Combobox(
        frame_filtros,
        values=["Todas", "Baixa", "Media", "Alta"],
        state="readonly",
        width=12
    )
    cb_prioridade.set("Todas")
    cb_prioridade.grid(row=0, column=3, padx=5)

    tk.Label(frame_filtros, text="Solicitante:").grid(row=0, column=4, padx=5, sticky="w")
    entry_solicitante = ttk.Entry(frame_filtros, width=20)
    entry_solicitante.grid(row=0, column=5, padx=5)

    # --- Tabela ---
    frame_tabela = tk.Frame(aba)
    frame_tabela.pack(fill="both", expand=True, padx=10, pady=5)

    colunas = ("id", "solicitante", "assunto", "tipo_solicitacao",
               "prioridade", "status", "abertura", "fechamento", "descricao")

    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=14)

    tabela.heading("id",               text="ID")
    tabela.heading("solicitante",      text="Solicitante")
    tabela.heading("assunto",          text="Assunto")
    tabela.heading("tipo_solicitacao", text="Tipo Solicitação")
    tabela.heading("prioridade",       text="Prioridade")
    tabela.heading("status",           text="Status")
    tabela.heading("abertura",         text="Abertura")
    tabela.heading("fechamento",       text="Fechamento")
    tabela.heading("descricao",        text="Descrição")

    tabela.column("id",               width=40,  anchor="center")
    tabela.column("solicitante",      width=130)
    tabela.column("assunto",          width=170)
    tabela.column("tipo_solicitacao", width=120)
    tabela.column("prioridade",       width=80,  anchor="center")
    tabela.column("status",           width=100, anchor="center")
    tabela.column("abertura",         width=85,  anchor="center")
    tabela.column("fechamento",       width=85,  anchor="center")
    tabela.column("descricao",        width=180)

    scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scrollbar.set)

    tabela.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # --- Rodapé ---
    frame_rodape = tk.Frame(aba)
    frame_rodape.pack(fill="x", padx=10, pady=5)

    lbl_total = tk.Label(frame_rodape, text="Total: 0 registro(s)", fg="blue")
    lbl_total.pack(side="left")

    # --- Funções ---
    def carregar():
        for item in tabela.get_children():
            tabela.delete(item)

        status     = cb_status.get()
        prioridade = cb_prioridade.get()
        solicitante = entry_solicitante.get().strip()

        query = """
            SELECT s.id_solicitacoes, u.nome, s.assunto, s.tipo_solicitacao,
                   s.prioridade, s.status, s.data_abertura,
                   COALESCE(s.data_fechamento, '-'),
                   COALESCE(s.descricao, '-')
            FROM solicitacoes s
            JOIN usuarios u ON s.id_usuario = u.id_usuario
            WHERE 1=1
        """
        params = []

        if status != "Todos":
            query += " AND s.status = %s"
            params.append(status)

        if prioridade != "Todas":
            query += " AND s.prioridade = %s"
            params.append(prioridade)

        if solicitante:
            query += " AND u.nome LIKE %s"
            params.append(f"%{solicitante}%")

        query += " ORDER BY s.data_abertura DESC"

        try:
            cursor.execute(query, params)
            dados = cursor.fetchall()

            for row in dados:
                tabela.insert("", tk.END, values=row)

            lbl_total.config(text=f"Total: {len(dados)} registro(s)")

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar solicitações: {e}")

    # Acoes de filtro
    entry_solicitante.bind("<KeyRelease>", lambda _event: carregar())
    cb_status.bind("<<ComboboxSelected>>", lambda _event: carregar())
    cb_prioridade.bind("<<ComboboxSelected>>", lambda _event: carregar())

    carregar()

    def mostrar_estatisticas_solicitacoes():
        estat_win = tk.Toplevel(aba)
        estat_win.title("Estatísticas de Solicitações")
        estat_win.geometry("400x300")
        estat_win.resizable(False, False)

        tree = ttk.Treeview(estat_win, columns=("descricao", "valor"), show="headings")
        tree.heading("descricao", text="Descrição")
        tree.heading("valor", text="Valor")
        tree.column("descricao", width=220)
        tree.column("valor", width=120, anchor="center")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        try:
            if estatisticas_solicitacoes:
                for desc, val in estatisticas_solicitacoes(cursor):
                    tree.insert("", tk.END, values=(desc, val))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar estatísticas: {e}")

# -----------------------------------
# ABA: SOLICITANTES
# -----------------------------------
def _aba_solicitantes(aba):
    # --- Busca ---
    frame_busca = tk.LabelFrame(aba, text="Busca", padx=10, pady=8)
    frame_busca.pack(fill="x", padx=10, pady=(10, 5))

    tk.Label(frame_busca, text="Nome:").grid(row=0, column=0, padx=5, sticky="w")
    entry_nome = ttk.Entry(frame_busca, width=30)
    entry_nome.grid(row=0, column=1, padx=5)

    # --- Tabela ---
    frame_tabela = tk.Frame(aba)
    frame_tabela.pack(fill="both", expand=True, padx=10, pady=5)

    colunas = ("id", "nome", "email", "total_solicitacoes")

    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=14)

    tabela.heading("id",                 text="ID")
    tabela.heading("nome",               text="Nome")
    tabela.heading("email",              text="Email")
    tabela.heading("total_solicitacoes", text="Total de Solicitações")

    tabela.column("id",                 width=50,  anchor="center")
    tabela.column("nome",               width=220)
    tabela.column("email",              width=260)
    tabela.column("total_solicitacoes", width=150, anchor="center")

    scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scrollbar.set)

    tabela.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # --- Rodapé ---
    frame_rodape = tk.Frame(aba)
    frame_rodape.pack(fill="x", padx=10, pady=5)

    lbl_total = tk.Label(frame_rodape, text="Total: 0 solicitante(s)", fg="blue")
    lbl_total.pack(side="left")

    # --- Funções ---
    def carregar():
        for item in tabela.get_children():
            tabela.delete(item)

        nome = entry_nome.get().strip()

        query = """
            SELECT u.id_usuario, u.nome, u.email,
                   COUNT(s.id_solicitacoes) AS total
            FROM usuarios u
            LEFT JOIN solicitacoes s ON u.id_usuario = s.id_usuario
            WHERE 1=1
        """
        params = []

        if nome:
            query += " AND u.nome LIKE %s"
            params.append(f"%{nome}%")

        query += " GROUP BY u.id_usuario, u.nome, u.email ORDER BY u.nome"

        try:
            cursor.execute(query, params)
            dados = cursor.fetchall()

            for row in dados:
                tabela.insert("", tk.END, values=row)

            lbl_total.config(text=f"Total: {len(dados)} solicitante(s)")

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar solicitantes: {e}")

    # Acoes de busca
    entry_nome.bind("<KeyRelease>", lambda _event: carregar())

    carregar()

    # --- Estatística: Total de Solicitantes por Tipo de Solicitação ---
    def mostrar_estatistica_solicitantes_por_tipo():
        estat_win = tk.Toplevel(aba)
        estat_win.title("Total de Solicitantes por Tipo de Solicitação")
        estat_win.geometry("400x300")
        estat_win.resizable(False, False)

        tree = ttk.Treeview(estat_win, columns=("tipo_solicitacao", "total_solicitantes"), show="headings")
        tree.heading("tipo_solicitacao", text="Tipo de Solicitação")
        tree.heading("total_solicitantes", text="Total de Solicitantes")
        tree.column("tipo_solicitacao", width=180)
        tree.column("total_solicitantes", width=180, anchor="center")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        query = '''
            SELECT s.tipo_solicitacao, COUNT(DISTINCT u.id_usuario) as total
            FROM usuarios u
            JOIN solicitacoes s ON u.id_usuario = s.id_usuario
            GROUP BY s.tipo_solicitacao
            ORDER BY s.tipo_solicitacao
        '''
        try:
            cursor.execute(query)
            dados = cursor.fetchall()
            for tipo, total in dados:
                tree.insert("", tk.END, values=(tipo, total))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar estatística: {e}")

    def mostrar_estatisticas_solicitantes():
        estat_win = tk.Toplevel(aba)
        estat_win.title("Estatísticas de Solicitantes")
        estat_win.geometry("400x300")
        estat_win.resizable(False, False)

        tree = ttk.Treeview(estat_win, columns=("descricao", "valor"), show="headings")
        tree.heading("descricao", text="Descrição")
        tree.heading("valor", text="Valor")
        tree.column("descricao", width=220)
        tree.column("valor", width=120, anchor="center")
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        try:
            if estatisticas_solicitantes:
                for desc, val in estatisticas_solicitantes(cursor):
                    tree.insert("", tk.END, values=(desc, val))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao buscar estatísticas: {e}")
