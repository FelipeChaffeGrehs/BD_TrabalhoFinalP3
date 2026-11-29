# Visualizacao.py
import tkinter as tk
from Inicializacoes import cursor

tabela = None   # a Interface define este valor ao criar a janela

def mostra_resultado():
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