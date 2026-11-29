# main.py
from Inicializacoes import conexao
from Interface import interface_usuario

if conexao is None:
    raise SystemExit("Não foi possível conectar ao banco.")

janela = interface_usuario()
janela.mainloop()