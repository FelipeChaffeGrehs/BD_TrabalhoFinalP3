import psycopg2
from Inicializacoes import conecta_bd, cursor_bd

def conecta_bd():
    try:
        conexao = psycopg2.connect(
            host="localhost",
            database="Netflinston",
            user="5432",
            password="123"
        )
        return conexao
    except Exception as e:
        print(f"Erro ao conectar à base de dados: {e}")
        return None

def cursor_bd(conexao):
    try:
        cursor = conexao.cursor()
        return cursor
    except Exception as e:
        print(f"Erro ao criar o cursor: {e}")
        return None

def fechar_conexao():
    cursor.close()
    conexao.close()
    janela.destroy()