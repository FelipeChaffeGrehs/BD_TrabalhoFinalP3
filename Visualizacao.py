from Inicializacoes import *
import psycopg2
import tkinter as tk

def mostra_resultado(titulo, linhas):
    for item in tabela.get_children():
        tabela.delete(item)

    colunas = [c.name for c in cursor.description]
    tabela["columns"] = colunas
    tabela["show"] = "headings"
    for col in colunas:
        tabela.heading(col, text=col)
        tabela.column(col, width=120)

    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)

