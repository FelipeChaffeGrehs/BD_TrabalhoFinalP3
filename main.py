import psycopg2

def conecta_bd():
    try:
        # Conexión a la base de datos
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

