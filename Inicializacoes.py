import psycopg2


def conecta_bd():
    try:
        conexao = psycopg2.connect(
            host="localhost",
            port="5433",
            database="Netflinston",
            user="postgres",
            password="teste"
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


conexao = conecta_bd()
cursor = cursor_bd(conexao)


def fechar_conexao(janela):
    cursor.close()
    conexao.close()
    janela.destroy()