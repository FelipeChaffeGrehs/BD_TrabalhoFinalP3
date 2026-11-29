
import tkinter as tk
from tkinter import ttk, messagebox
import Visualizacao
from Inicializacoes import fechar_conexao
from Consultas import *


def interface_usuario():
    janela = tk.Tk()
    janela.title("Trabalho de Banco de Dados")
    janela.geometry("900x500")

    # ---------- Consultas sem parâmetro ----------
    frame1 = tk.LabelFrame(janela, text="Consultas sem parâmetro")
    frame1.pack(fill="x", padx=10, pady=5)

    consultas = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
    for i, consulta in enumerate(consultas, start=1):
        tk.Button(frame1, text=f"Consulta {i}", command=consulta).pack(side="left", padx=5, pady=5)

    # ---------- Consulta com parâmetro 1 (data) ----------
    frame2 = tk.LabelFrame(janela, text="Consulta com parâmetro 1: assinantes sem atividade desde a data")
    frame2.pack(fill="x", padx=10, pady=5)
    tk.Label(frame2, text="Data (AAAA-MM-DD):").pack(side="left", padx=5)
    entrada1 = tk.Entry(frame2)
    entrada1.pack(side="left", padx=5)
    tk.Button(frame2, text="Buscar",
              command=lambda: consulta_param_1(entrada1.get())).pack(side="left", padx=5)

    # ---------- Consulta com parâmetro 2 (intervalo de anos) ----------
    frame3 = tk.LabelFrame(janela, text="Consulta com parâmetro 2: sessões por título lançado entre anos")
    frame3.pack(fill="x", padx=10, pady=5)
    tk.Label(frame3, text="Ano mínimo:").pack(side="left", padx=5)
    entrada_min = tk.Entry(frame3, width=10)
    entrada_min.pack(side="left", padx=5)
    tk.Label(frame3, text="Ano máximo:").pack(side="left", padx=5)
    entrada_max = tk.Entry(frame3, width=10)
    entrada_max.pack(side="left", padx=5)

    def buscar_param_2():
        try:
            ano_min = int(entrada_min.get())
            ano_max = int(entrada_max.get())
        except ValueError:
            messagebox.showerror("Entrada inválida", "Digite anos válidos (números inteiros).")
            return
        consulta_param_2(ano_min, ano_max)

    tk.Button(frame3, text="Buscar", command=buscar_param_2).pack(side="left", padx=5)

    # ---------- Tabela de resultados ----------
    # fica guardada no módulo Visualizacao, que é quem a preenche
    Visualizacao.tabela = ttk.Treeview(janela)
    Visualizacao.tabela.pack(fill="both", expand=True, padx=10, pady=10)

    # ---------- Fechar conexão ao sair ----------
    janela.protocol("WM_DELETE_WINDOW", lambda: fechar_conexao(janela))

    return janela