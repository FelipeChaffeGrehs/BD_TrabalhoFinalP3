import psycopg2
from Inicializacoes import conecta_bd, cursor_bd
from Interface import interface_usuario

conexao = conecta_bd()
cursor = cursor_bd(conexao)

interface_usuario()

