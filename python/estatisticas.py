def estatisticas_solicitacoes(cursor):
    """
    Retorna estatísticas gerais das solicitações.
    """
    stats = []
    # Total de solicitações
    cursor.execute("SELECT COUNT(*) FROM solicitacoes")
    stats.append(("Total de Solicitações", cursor.fetchone()[0]))
    # Total de solicitantes
    cursor.execute("SELECT COUNT(DISTINCT id_usuario) FROM solicitacoes")
    stats.append(("Total de Solicitantes", cursor.fetchone()[0]))
    # Total de solicitações por prioridade
    cursor.execute("SELECT prioridade, COUNT(*) FROM solicitacoes GROUP BY prioridade")
    for prioridade, total in cursor.fetchall():
        stats.append((f"Solicitações - Prioridade {prioridade}", total))
    # Total de solicitações por tipo
    cursor.execute("SELECT tipo_solicitacao, COUNT(*) FROM solicitacoes GROUP BY tipo_solicitacao")
    for tipo, total in cursor.fetchall():
        stats.append((f"Solicitações - Tipo {tipo}", total))
    return stats

def estatisticas_solicitantes(cursor):
    """
    Retorna estatísticas gerais dos solicitantes.
    """
    stats = []
    cursor.execute("SELECT COUNT(*) FROM usuarios")
    stats.append(("Total de Solicitantes", cursor.fetchone()[0]))
    cursor.execute("SELECT COUNT(DISTINCT id_usuario) FROM solicitacoes")
    stats.append(("Solicitantes com Solicitações", cursor.fetchone()[0]))
    cursor.execute("SELECT u.nome, MAX(s.prioridade) FROM usuarios u JOIN solicitacoes s ON u.id_usuario = s.id_usuario GROUP BY u.id_usuario, u.nome")
    prioridades = {}
    for nome, prioridade in cursor.fetchall():
        if prioridade:
            prioridades[prioridade] = prioridades.get(prioridade, 0) + 1
    for prioridade, total in prioridades.items():
        stats.append((f"Solicitantes - Prioridade {prioridade}", total))
    cursor.execute("SELECT s.tipo_solicitacao, COUNT(DISTINCT u.id_usuario) FROM usuarios u JOIN solicitacoes s ON u.id_usuario = s.id_usuario GROUP BY s.tipo_solicitacao")
    for tipo, total in cursor.fetchall():
        stats.append((f"Solicitantes - Tipo {tipo}", total))
    return stats

def estatistica_solicitantes_por_tipo(cursor):
    """
    Retorna total de solicitantes por tipo de solicitação.
    """
    cursor.execute('''
        SELECT s.tipo_solicitacao, COUNT(DISTINCT u.id_usuario) as total
        FROM usuarios u
        JOIN solicitacoes s ON u.id_usuario = s.id_usuario
        GROUP BY s.tipo_solicitacao
        ORDER BY s.tipo_solicitacao
    ''')
    return cursor.fetchall()
