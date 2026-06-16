import mysql.connector
from mysql.connector import Error

def criar_conexao():
    try:
        conexao = mysql.connector.connect(
            host="172.16.12.14",       # ou o IP do servidor
            user="BD240226187",     # seu usuário MySQL
            password="Qoatg7",   # sua senha
            database="BD240226187"    # nome do banco
        )
        if conexao.is_connected():
            print("Conexão com MySQL realizada com sucesso!")
            return conexao
    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None