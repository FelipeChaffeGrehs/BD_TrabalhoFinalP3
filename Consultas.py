import psycopg2
from Execucao import executar


def c1():

    executar("""
        SELECT pl.nome AS plano, g.nome as genero, COUNT(*) AS sessoes
        FROM VISUALIZACAO_AGREGADA v
        JOIN PLANO pl         ON pl.id_plano  = v.id_plano
        JOIN TITULO_GENERO tg ON tg.id_titulo = v.id_titulo
        JOIN GENERO g         ON g.id_genero  = tg.id_genero
        WHERE v.status_assinatura = 'ATIVA'
        GROUP BY pl.nome, g.nome
        ORDER BY pl.nome, g.nome, sessoes;
    """)
    


def c2():

    executar("""
        SELECT g.nome AS genero, COUNT(DISTINCT h.id_perfil) AS perfis_que_concluiram
        FROM GENERO g
        JOIN TITULO_GENERO tg ON tg.id_genero = g.id_genero
        JOIN HISTORICO_VISUALIZACAO h ON h.id_titulo = tg.id_titulo
        WHERE h.concluido = TRUE
        GROUP BY g.nome
        HAVING COUNT(DISTINCT h.id_perfil) >= 3
        ORDER BY perfis_que_concluiram DESC, g.nome;
    """)
    


def c3():

    executar("""
        SELECT pl.nome AS plano, COUNT(DISTINCT u.id_usuario) AS assinantes, COUNT(p.id_perfil) AS perfis
        FROM PLANO pl
        JOIN USUARIO u ON u.id_plano = pl.id_plano
        JOIN PERFIL p  ON p.id_usuario = u.id_usuario
        WHERE u.status_assinatura = 'ATIVA'
        GROUP BY pl.nome
        ORDER BY pl.nome;""")

def c4():

    executar("""
        SELECT g.nome AS genero, t.nome AS titulo, t.duracao_minutos
        FROM TITULO t
        JOIN TITULO_GENERO tg ON tg.id_titulo = t.id_titulo
        JOIN GENERO g         ON g.id_genero  = tg.id_genero
        WHERE t.duracao_minutos > (SELECT AVG(t2.duracao_minutos)
                                FROM TITULO t2
                                JOIN TITULO_GENERO tg2 ON tg2.id_titulo = t2.id_titulo
                                WHERE tg2.id_genero = g.id_genero)
        ORDER BY g.nome, t.nome;
    """)

def c5():

    executar("""
        SELECT u.nome_titular, u.email, pl.nome AS plano
        FROM USUARIO u
        JOIN PLANO pl ON pl.id_plano = u.id_plano
        WHERE u.status_assinatura = 'ATIVA'
        AND NOT EXISTS (SELECT 1
                        FROM PERFIL p
                        JOIN HISTORICO_VISUALIZACAO h ON h.id_perfil = p.id_perfil
                        WHERE p.id_usuario = u.id_usuario
                            AND h.data_hora_inicio >= '2026-10-08')
        ORDER BY u.nome_titular;""")
    
def c6():

    executar("""
        SELECT g.nome AS genero, p.nome_perfil
        FROM PERFIL p
        CROSS JOIN GENERO g
        WHERE EXISTS (SELECT 1
                    FROM TITULO_GENERO tg
                    WHERE tg.id_genero = g.id_genero)
        AND NOT EXISTS (SELECT tg.id_titulo
                        FROM TITULO_GENERO tg
                        WHERE tg.id_genero = g.id_genero
                        EXCEPT
                        SELECT h.id_titulo
                        FROM HISTORICO_VISUALIZACAO h
                        WHERE h.id_perfil = p.id_perfil)
        ORDER BY g.nome, p.nome_perfil;""")
    

def c7():

    executar("""
        SELECT t.nome AS titulo, t.ano_lancamento, pl.nome AS plano, COUNT(*) AS sessoes
        FROM VISUALIZACAO_AGREGADA v
        JOIN TITULO t ON t.id_titulo = v.id_titulo
        JOIN PLANO pl ON pl.id_plano = v.id_plano
        WHERE t.ano_lancamento >= 2022
        GROUP BY t.nome, t.ano_lancamento, pl.nome
        ORDER BY t.ano_lancamento DESC, t.nome, sessoes DESC;""")
    

def c8():

    executar("""
        SELECT t.nome AS titulo, COUNT(*) AS vezes_salvo
        FROM TITULO t
        JOIN MINHA_LISTA ml ON ml.id_titulo = t.id_titulo
        JOIN PERFIL p       ON p.id_perfil  = ml.id_perfil
        WHERE p.eh_kids = TRUE
        GROUP BY t.nome
        ORDER BY vezes_salvo DESC, t.nome;""")
    

def c9():

    executar("""
        SELECT p.nome_perfil, p.classificacao_max, t.nome AS titulo, t.classificacao_etaria
        FROM HISTORICO_VISUALIZACAO h
        JOIN PERFIL p ON p.id_perfil = h.id_perfil
        JOIN TITULO t ON t.id_titulo = h.id_titulo
        WHERE t.classificacao_etaria > p.classificacao_max
        ORDER BY p.nome_perfil;""")

def c10():

    executar("""
        SELECT p.nome_perfil, t.nome AS titulo, ml.data_inclusao
        FROM MINHA_LISTA ml
        JOIN PERFIL p ON p.id_perfil = ml.id_perfil
        JOIN TITULO t ON t.id_titulo = ml.id_titulo
        WHERE NOT EXISTS (SELECT 1
                        FROM HISTORICO_VISUALIZACAO h
                        WHERE h.id_perfil = ml.id_perfil
                            AND h.id_titulo = ml.id_titulo)
        ORDER BY p.nome_perfil, ml.data_inclusao;""")

def consulta_param_1(data_inicio):
    executar("""
        SELECT u.nome_titular, u.email, pl.nome AS plano
        FROM USUARIO u
        JOIN PLANO pl ON pl.id_plano = u.id_plano
        WHERE u.status_assinatura = 'ATIVA'
        AND NOT EXISTS (SELECT 1
                        FROM PERFIL p
                        JOIN HISTORICO_VISUALIZACAO h ON h.id_perfil = p.id_perfil
                        WHERE p.id_usuario = u.id_usuario
                            AND h.data_hora_inicio >= %s)
        ORDER BY u.nome_titular;
    """, (data_inicio,))


def consulta_param_2(ano_min, ano_max):
    executar("""
        SELECT t.nome AS titulo, t.ano_lancamento, pl.nome AS plano, COUNT(*) AS sessoes
        FROM VISUALIZACAO_AGREGADA v
        JOIN TITULO t ON t.id_titulo = v.id_titulo
        JOIN PLANO pl ON pl.id_plano = v.id_plano
        WHERE t.ano_lancamento BETWEEN %s AND %s
        GROUP BY t.nome, t.ano_lancamento, pl.nome
        ORDER BY t.ano_lancamento DESC, t.nome, sessoes DESC;
    """, (ano_min, ano_max))
