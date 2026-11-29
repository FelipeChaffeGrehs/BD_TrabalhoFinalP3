import psycopg2
from tkinter import messagebox
from Inicializacoes import conexao, cursor
from Visualizacao import mostra_resultado


def executar(comando, parametro=None):
    try:
        cursor.execute(comando, parametro)   
        mostra_resultado()
    except psycopg2.Error as e:
        messagebox.showerror("Erro na transação", str(e))
    finally:
        conexao.rollback()