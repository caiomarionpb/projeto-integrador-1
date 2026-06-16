import re
import tkinter as tk
import unicodedata
from datetime import date
from tkinter import messagebox, ttk

from utils import centralizar, limpar_tela


ASSUNTOS_PADRAO = [
    "Veiculo",
    "Reserva",
    "Contrato",
    "Pagamento",
    "Cliente",
    "Manutencao",
    "Documentacao",
    "Multa",
    "Devolucao",
    "Retirada",
]
TIPOS_SOLICITACAO_PADRAO = [
    "Problema",
    "Solicitacao",
    "Cancelamento",
    "Alteracao",
    "Consulta",
    "Reclamacao",
]

STATUS_PADRAO = ["Aberta", "Em andamento", "Fechado"]
PRIORIDADES_PADRAO = ["Baixa", "Media", "Alta"]


def _norm(texto):
    texto = (texto or "").strip().lower()
    texto = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in texto if not unicodedata.combining(c))


def _parse_enum(type_definition):
    if not type_definition:
        return []
    return re.findall(r"'([^']*)'", type_definition)


def _match_valor(valor_desejado, valores):
    if not valores:
        return valor_desejado
    alvo = _norm(valor_desejado)
    for valor in valores:
        if _norm(valor) == alvo:
            return valor
    return valores[0]


def _escolher_id_coluna(cursor):
    try:
        cursor.execute("SHOW COLUMNS FROM solicitacoes")
        colunas = cursor.fetchall()
    except Exception:
        return "id_solicitacoes"

    nomes = {c[0] for c in colunas}
    if "id_solicitacoes" in nomes:
        return "id_solicitacoes"
    if "id_solicitacao" in nomes:
        return "id_solicitacao"
    return "id_solicitacoes"


def _carregar_enums(cursor):
    try:
        cursor.execute("SHOW COLUMNS FROM solicitacoes")
        colunas = cursor.fetchall()
    except Exception:
        return (
            ASSUNTOS_PADRAO,
            TIPOS_SOLICITACAO_PADRAO,
            STATUS_PADRAO,
            PRIORIDADES_PADRAO,
        )

    por_nome = {c[0]: c for c in colunas}
    assuntos = _parse_enum(por_nome.get("assunto", ["", ""])[1]) or ASSUNTOS_PADRAO
    tipo_solicitacao = _parse_enum(por_nome.get("tipo_solicitacao", ["", ""])[1]) or TIPOS_SOLICITACAO_PADRAO
    status = _parse_enum(por_nome.get("status", ["", ""])[1]) or STATUS_PADRAO
    prioridade = _parse_enum(por_nome.get("prioridade", ["", ""])[1]) or PRIORIDADES_PADRAO
    return assuntos, tipo_solicitacao, status, prioridade


def calcular_prioridade(assunto, tipo_solicitacao, prioridades_validas):
    assunto_norm = _norm(assunto)
    solicitacao = _norm(tipo_solicitacao)

    if "manutencao" in assunto_norm:
        base = "Alta"
    elif "devolucao" in assunto_norm or "multa" in assunto_norm:
        base = "Alta"
    elif "reclamacao" in solicitacao or "reserva" in assunto_norm:
        base = "Media"
    else:
        base = "Baixa"

    return _match_valor(base, prioridades_validas)


def pagina_solicitacoes(sistema, cursor, conexao, usuario_logado, voltar_callback):
    limpar_tela(sistema)

    id_coluna = _escolher_id_coluna(cursor)
    assuntos, tipos_solicitacao, status_validos, prioridades_validas = _carregar_enums(cursor)
    status_aberta = _match_valor("Aberta", status_validos)

    id_selecionada = {"valor": None}

    tk.Label(
        sistema,
        text=f"CRUD de Solicitacoes - Bem-vindo, {usuario_logado[1]}",
        font=("Segoe UI", 14, "bold"),
    ).pack(pady=10)

    frame_info = tk.Frame(sistema, bg="#f8faff", bd=1, relief="solid", padx=12, pady=8)
    frame_info.pack(pady=5, padx=20, fill="x")

    tk.Label(
        frame_info,
        text="Descricao da solicitacao selecionada",
        font=("Segoe UI", 11, "bold"),
        fg="#22384d",
    ).pack(anchor="w", pady=(0, 6))

    detalhes_label = tk.Label(
        frame_info,
        text="Selecione uma solicitacao na tabela para visualizar aqui.",
        fg="#22384d",
        bg="#f8faff",
        font=("Segoe UI", 12),
        justify="left",
        anchor="w",
        wraplength=820,
    )
    detalhes_label.pack(anchor="w", pady=(0, 2), fill="x")

    frame_botoes = tk.Frame(sistema)
    frame_botoes.pack(pady=10)

    id_label = tk.Label(sistema, text="ID selecionado: nenhum", fg="blue", font=("Segoe UI", 10, "bold"))
    id_label.pack(pady=(0, 8))

    frame_tabela = tk.Frame(sistema, bg="#f8faff", bd=1, relief="solid", padx=8, pady=8)
    frame_tabela.pack(fill="both", expand=True, padx=20, pady=10)

    colunas = (
        "id_solicitacao",
        "solicitante",
        "tipo_solicitacao",
        "assunto",
        "descricao",
        "prioridade",
        "status",
        "data_abertura",
        "data_fechamento",
    )
    tabela = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=10)

    tabela.heading("id_solicitacao", text="ID")
    tabela.heading("solicitante", text="Solicitante")
    tabela.heading("tipo_solicitacao", text="Tipos")
    tabela.heading("assunto", text="Assunto")
    tabela.heading("descricao", text="Descricao")
    tabela.heading("prioridade", text="Prioridade")
    tabela.heading("status", text="Status")
    tabela.heading("data_abertura", text="Abertura")
    tabela.heading("data_fechamento", text="Fechamento")

    tabela.column("id_solicitacao", width=70, anchor="center")
    tabela.column("solicitante", width=140)
    tabela.column("tipo_solicitacao", width=120)
    tabela.column("assunto", width=150)
    tabela.column("descricao", width=180)
    tabela.column("prioridade", width=80, anchor="center")
    tabela.column("status", width=110, anchor="center")
    tabela.column("data_abertura", width=90, anchor="center")
    tabela.column("data_fechamento", width=90, anchor="center")

    tabela.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=tabela.yview)
    tabela.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    def limpar_selecao():
        id_selecionada["valor"] = None
        id_label.config(text="ID selecionado: nenhum")
        detalhes_label.config(text="Selecione uma solicitacao na tabela para visualizar aqui.")

    def listar_solicitacoes():
        for item in tabela.get_children():
            tabela.delete(item)

        try:
            cursor.execute(
                f"""
                SELECT s.{id_coluna}, u.nome, s.tipo_solicitacao, s.assunto,
                       s.descricao, s.prioridade, s.`status`, s.data_abertura, s.data_fechamento
                FROM solicitacoes s
                LEFT JOIN usuarios u ON u.id_usuario = s.id_usuario
                ORDER BY s.{id_coluna} DESC
                """
            )
            for solicitacao in cursor.fetchall():
                valores = list(solicitacao)
                if len(valores) >= 2 and valores[1] is None:
                    valores[1] = f"ID {usuario_logado[0]}"
                if len(valores) >= 9 and valores[8] is None:
                    valores[8] = ""
                tabela.insert("", tk.END, values=valores)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao listar solicitacoes: {e}")

    def abrir_tela_nova_solicitacao():
        janela_nova = tk.Toplevel(sistema)
        janela_nova.title("Nova Solicitacao")
        janela_nova.resizable(False, False)
        janela_nova.configure(bg="#eef2f7")
        janela_nova.transient(sistema)
        janela_nova.grab_set()
        centralizar(janela_nova, 420, 290)

        frame_nova = tk.Frame(janela_nova, padx=15, pady=10, bg="#eef2f7")
        frame_nova.pack(fill="both", expand=True)

        tk.Label(frame_nova, text="Cadastrar Solicitacao", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 8), sticky="w"
        )
        tk.Label(frame_nova, text=f"Solicitante: {usuario_logado[1]}").grid(
            row=1, column=0, columnspan=2, sticky="w", pady=(0, 8)
        )

        tk.Label(frame_nova, text="Tipos").grid(row=2, column=0, sticky="w", pady=4)
        tipo_solicitacao_combo = ttk.Combobox(frame_nova, values=tipos_solicitacao, state="readonly")
        tipo_solicitacao_combo.grid(row=2, column=1, sticky="ew", pady=4)

        tk.Label(frame_nova, text="Assunto").grid(row=3, column=0, sticky="w", pady=4)
        assunto_combo = ttk.Combobox(frame_nova, values=assuntos, state="readonly")
        assunto_combo.grid(row=3, column=1, sticky="ew", pady=4)

        tk.Label(frame_nova, text="Descricao").grid(row=4, column=0, sticky="w", pady=4)
        descricao_entry = ttk.Entry(frame_nova)
        descricao_entry.grid(row=4, column=1, sticky="ew", pady=4)

        prioridade_label = tk.Label(frame_nova, text="Prioridade calculada: -", fg="blue")
        prioridade_label.grid(row=5, column=0, columnspan=2, sticky="w", pady=(4, 8))

        frame_nova.columnconfigure(1, weight=1)

        def atualizar_prioridade(_event=None):
            assunto = assunto_combo.get().strip()
            tipo_solicitacao = tipo_solicitacao_combo.get().strip()
            if not assunto or not tipo_solicitacao:
                prioridade_label.config(text="Prioridade calculada: -")
                return
            prioridade = calcular_prioridade(assunto, tipo_solicitacao, prioridades_validas)
            prioridade_label.config(text=f"Prioridade calculada: {prioridade}")

        def confirmar_cadastro():
            assunto = assunto_combo.get().strip()
            tipo_solicitacao = tipo_solicitacao_combo.get().strip()
            descricao = descricao_entry.get().strip()

            if not assunto or not tipo_solicitacao:
                messagebox.showerror("Erro", "Selecione o assunto e os tipos.")
                return

            prioridade = calcular_prioridade(assunto, tipo_solicitacao, prioridades_validas)
            hoje = date.today()

            try:
                cursor.execute(
                    """
                    INSERT INTO solicitacoes (
                        id_usuario, assunto, tipo_solicitacao, descricao,
                        prioridade, `status`, data_abertura, data_fechamento
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        usuario_logado[0],
                        assunto,
                        tipo_solicitacao,
                        descricao,
                        prioridade,
                        status_aberta,
                        hoje,
                        None,
                    ),
                )
                conexao.commit()

                messagebox.showinfo("Sucesso", f"Solicitacao cadastrada com prioridade {prioridade}.")
                janela_nova.destroy()
                limpar_selecao()
                listar_solicitacoes()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao abrir solicitacao: {e}")

        assunto_combo.bind("<<ComboboxSelected>>", atualizar_prioridade)
        tipo_solicitacao_combo.bind("<<ComboboxSelected>>", atualizar_prioridade)

        frame_botoes_nova = tk.Frame(frame_nova, bg="#eef2f7")
        frame_botoes_nova.grid(row=6, column=0, columnspan=2, pady=10)

        ttk.Button(frame_botoes_nova, text="Salvar", command=confirmar_cadastro).grid(row=0, column=0, padx=5)
        ttk.Button(frame_botoes_nova, text="Cancelar", command=janela_nova.destroy).grid(row=0, column=1, padx=5)

    def selecionar_solicitacao(_event):
        item_selecionado = tabela.focus()
        if not item_selecionado:
            return
        valores = tabela.item(item_selecionado, "values")
        if not valores:
            return

        id_solicitacao = valores[0]
        descricao = valores[4] if valores[4] else "-"
        id_selecionada["valor"] = id_solicitacao
        id_label.config(text=f"ID selecionado: {id_solicitacao}")
        detalhes_label.config(text=descricao)

    def excluir_solicitacao():
        id_solicitacao = id_selecionada["valor"]
        if id_solicitacao is None:
            messagebox.showerror("Erro", "Selecione uma solicitacao para excluir.")
            return

        if not messagebox.askyesno("Confirmacao", "Deseja realmente excluir esta solicitacao?"):
            return

        try:
            cursor.execute(f"DELETE FROM solicitacoes WHERE {id_coluna} = %s", (id_solicitacao,))
            conexao.commit()
            messagebox.showinfo("Sucesso", "Solicitacao excluida com sucesso.")
            limpar_selecao()
            listar_solicitacoes()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao excluir solicitacao: {e}")

    def abrir_tela_status():
        id_solicitacao = id_selecionada["valor"]
        if id_solicitacao is None:
            messagebox.showerror("Erro", "Selecione uma solicitacao para atualizar o status.")
            return

        item = tabela.focus()
        valores = tabela.item(item, "values")
        status_atual = valores[6] if valores and len(valores) > 6 else status_aberta

        janela_status = tk.Toplevel(sistema)
        janela_status.title("Atualizar Status")
        janela_status.resizable(False, False)
        janela_status.configure(bg="#eef2f7")
        janela_status.grab_set()
        janela_status.transient(sistema)
        centralizar(janela_status, 340, 200)

        frame_status = tk.Frame(janela_status, bg="#eef2f7", padx=14, pady=12)
        frame_status.pack(fill="both", expand=True)

        tk.Label(frame_status, text=f"Solicitacao ID {id_solicitacao}", font=("Segoe UI", 12, "bold")).pack(pady=(0, 8))
        tk.Label(frame_status, text="Novo status").pack()

        status_combo = ttk.Combobox(frame_status, values=status_validos, state="readonly")
        status_combo.pack(pady=8, padx=15)
        status_combo.set(status_atual if status_atual in status_validos else status_aberta)

        def salvar_status():
            novo_status = status_combo.get().strip()
            if not novo_status:
                messagebox.showerror("Erro", "Selecione um status.")
                return

            data_fechamento = date.today() if _norm(novo_status).startswith("fech") else None

            try:
                cursor.execute(
                    f"UPDATE solicitacoes SET `status` = %s, data_fechamento = %s WHERE {id_coluna} = %s",
                    (novo_status, data_fechamento, id_solicitacao),
                )
                conexao.commit()

                messagebox.showinfo("Sucesso", "Status atualizado com sucesso.")
                janela_status.destroy()
                listar_solicitacoes()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar status: {e}")

        frame_botoes_status = tk.Frame(frame_status, bg="#eef2f7")
        frame_botoes_status.pack(pady=4)

        ttk.Button(frame_botoes_status, text="Salvar", command=salvar_status).grid(row=0, column=0, padx=5)
        ttk.Button(frame_botoes_status, text="Cancelar", command=janela_status.destroy).grid(row=0, column=1, padx=5)

    ttk.Button(frame_botoes, text="Nova Solicitacao", command=abrir_tela_nova_solicitacao).grid(row=0, column=0, padx=5)
    ttk.Button(frame_botoes, text="Atualizar Status", command=abrir_tela_status).grid(row=0, column=1, padx=5)
    ttk.Button(frame_botoes, text="Excluir", command=excluir_solicitacao).grid(row=0, column=2, padx=5)
    ttk.Button(frame_botoes, text="Sair", command=lambda: voltar_callback(usuario_logado)).grid(row=0, column=3, padx=5)

    tabela.bind("<<TreeviewSelect>>", selecionar_solicitacao)
    listar_solicitacoes()
