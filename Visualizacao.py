from Inicializacoes import *
import psycopg2

def mostra_resultado(titulo, linhas):
    print(f"\n=== {titulo} ===")
    if not linhas:
        print("Nenhum resultado.")
    for linha in linhas:
        print(linha)

