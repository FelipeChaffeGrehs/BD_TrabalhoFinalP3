import tkinter as tk
from tkinter import ttk, messagebox
import psycopg2
from Inicializacoes import conecta_bd, cursor_bd
from Consultas import *

def interface_usuario():
    janela = tk.Tk()
    janela.title("Trabalho de Banco de Dados")
    janela.geometry("800x500")

    # Consultas sem parâmetro
    frame1 = tk.LabelFrame(janela, text="Consultas sem parâmetro")
    frame1.pack(fill="x", padx=10, pady=5)
    tk.Button(frame1, text="Consulta 1", command=c1).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 2", command=c2).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 3", command=c3).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 4", command=c4).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 5", command=c5).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 6", command=c6).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 7", command=c7).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 8", command=c8).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 9", command=c9).pack(side="left", padx=5, pady=5)
    tk.Button(frame1, text="Consulta 10", command=c10).pack(side="left", padx=5, pady=5)


    # Consulta com parâmetro 1
    frame2 = tk.LabelFrame(janela, text="Consulta com parâmetro 1")
    frame2.pack(fill="x", padx=10, pady=5)
    tk.Label(frame2, text="Valor:").pack(side="left", padx=5)
    entrada1 = tk.Entry(frame2)
    entrada1.pack(side="left", padx=5)
    tk.Button(frame2, text="Buscar", command=consulta_param_1).pack(side="left", padx=5)

    # Consulta com parâmetro 2
    frame3 = tk.LabelFrame(janela, text="Consulta com parâmetro 2")
    frame3.pack(fill="x", padx=10, pady=5)
    tk.Label(frame3, text="Mínimo:").pack(side="left", padx=5)
    entrada_min = tk.Entry(frame3, width=10)
    entrada_min.pack(side="left", padx=5)
    tk.Label(frame3, text="Máximo:").pack(side="left", padx=5)
    entrada_max = tk.Entry(frame3, width=10)
    entrada_max.pack(side="left", padx=5)
    tk.Button(frame3, text="Buscar", command=consulta_param_2).pack(side="left", padx=5)

    # Tabela de resultados
    tabela = ttk.Treeview(janela)
    tabela.pack(fill="both", expand=True, padx=10, pady=10)

    return janela


janela.protocol("WM_DELETE_WINDOW", fechar)
janela.mainloop()
