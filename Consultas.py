import psycopg2
from Inicializacoes import conecta_bd, cursor_bd

def c1(cursor, conexao):

    """Consulta quantidade de sessões por plano e gênero, utilizando a VISUALIZACAO_AGREGADA. Projeta o tipo de 
    plano, o nome do gênero e o número de sessões. As instâncias têm contas ativas nos três planos com consumo, para
    que o agrupamento produza várias combinações de plano e gênero. Há também sessões de uma conta cancelada (Diego)
    e de uma suspensa (Fábio), que devem ser descartadas pelo filtro de status. Títulos com dois gêneros (Terror na
    Cozinha, Aventuras do Leãozinho) verificam que a sessão é contada em cada gênero. O plano Família, sem nenhuma
    sessão, confirma que planos sem consumo não aparecem. """


    cursor.execute("""
        SELECT pl.nome AS plano, g.nome as genero, COUNT(*) AS sessoes
        FROM VISUALIZACAO_AGREGADA v
        JOIN PLANO pl         ON pl.id_plano  = v.id_plano
        JOIN TITULO_GENERO tg ON tg.id_titulo = v.id_titulo
        JOIN GENERO g         ON g.id_genero  = tg.id_genero
        WHERE v.status_assinatura = 'ATIVA'
        GROUP BY pl.nome, g.nome
        ORDER BY pl.nome, g.nome, sessoes;
    """)
    return cursor.fetchall()

def c2(cursor, conexao):

    """Consulta os gêneros cujos filmes já foram vistos por ao menos 3 perfis diferentes. Projeta o nome do gênero
    e a quantidade de perfis que concluiram filmes desse gênero. Os gêneros cobrem situações diferentes diante do
    limite de 3 perfis: Comédia (7) e Terror (4) bem acima dele, Documentário com exatamente 3 (caso de borda) e
    Ação, Drama e Animação abaixo dele. Musical não tem nenhuma sessão. Há também sessões não concluídas (como a
    de Ana em Terror na Cozinha), que testam se o filtro concluido = TRUE as ignora."""
        
    cursor.execute("""
        SELECT g.nome AS genero, COUNT(DISTINCT h.id_perfil) AS perfis_que_concluiram
        FROM GENERO g
        JOIN TITULO_GENERO tg ON tg.id_genero = g.id_genero
        JOIN HISTORICO_VISUALIZACAO h ON h.id_titulo = tg.id_titulo
        WHERE h.concluido = TRUE
        GROUP BY g.nome
        HAVING COUNT(DISTINCT h.id_perfil) >= 3
        ORDER BY perfis_que_concluiram DESC, g.nome;
    """)
    return cursor.fetchall()

def c3(cursor, conexao):

    """Consulta o número de assinantes ativos e de perfis por plano. Projeta o tipo de plano, o número de assinantes 
    e o número de perfis correspondente. Há assinantes com um e com dois perfis, o que exige o COUNT(DISTINCT) para
    não contar a mesma conta duas vezes. Os planos têm quantidades diferentes de perfis (2, 3 e 4), então o resultado
    muda de linha para linha. Diego (cancelada) e Fábio (suspensa) mostram que contas inativas ficam de fora, e o 
    plano Família não tem assinantes."""
    
    cursor.execute("""
        SELECT pl.nome AS plano, COUNT(DISTINCT u.id_usuario) AS assinantes, COUNT(p.id_perfil) AS perfis
        FROM PLANO pl
        JOIN USUARIO u ON u.id_plano = pl.id_plano
        JOIN PERFIL p  ON p.id_usuario = u.id_usuario
        WHERE u.status_assinatura = 'ATIVA'
        GROUP BY pl.nome
        ORDER BY pl.nome;""")
    return cursor.fetchall()

def c4(cursor, conexao):

    """Consulta o nome dos filmes que possuem duração maior que a média do seu gênero. Projeta o nome do filme, seu 
    gênero e a sua duração em minutos. Os dados incluem um título exatamente igual à média do seu gênero (Terror, 
    média 100, com Terror na Cozinha de 100), que testa o > estrito. Gêneros com um único título (Documentário e
    Animação) devem ficar sem resultado. Títulos com dois gêneros são comparados com cada média separadamente:
    Corrida Mortal passa em Ação e em Drama, e Terror na Cozinha só passa em Comédia. Há ainda títulos abaixo da
    média, que devem ser excluídos."""
    
    cursor.execute("""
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
    return cursor.fetchall()

def c5(cursor, conexao):

    """Consulta de contas ativas que não possuem nenhuma reprodução desde 08/10/2026. Projeta o nome do 
    usuário, seu email e tipo de plano. Os usuários cobrem todas as situações de atividade em relação à data de
    corte: contas com sessões recentes (Ana, Carla, Elisa), uma conta com atividade só antiga (Gabriela) e uma 
    sem nenhuma sessão (Hugo). Bruno tem dois perfis, um sem atividade recente e outro ativo, o que verifica que
    a conta só é listada se nenhum de seus perfis assistiu desde a data de corte. Diego e Fábio têm sessões antigas,
    mas não são ativos, então testam o filtro de status."""
    
    cursor.execute("""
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
    return cursor.fetchall()

def c6(cursor, conexao):

    """Consulta de perfis que assistiram todos os filmes pertencentes à um mesmo gênero. Projeta o nome do gênero e 
    o nome dos perfis correspondentes. No gênero Terror aparecem todos os casos relevantes: quem assistiu a todos os
    títulos (Bruno), quem os iniciou todos sem concluir um deles (Ana, que ainda entra), quem assistiu a só 2 de 3
    (Elisa e Diego) e quem não assistiu a nenhum (Hugo). Há gêneros com título único (Documentário, Animação),
    gêneros que ninguém completou (Comédia, Drama) e um sem títulos (Musical)."""
    
    cursor.execute("""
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
    return cursor.fetchall()

def c7(cursor, conexao):

    """Consulta os filmes mais recentes (2022 em diante) e seu desempenho em sessões por plano. Projeta o nome
    do filme, o número de sessões, o ano de lançamento e o tipo de plano. O conjunto tem títulos exatamente no ano
    de corte (2022, incluídos) e logo antes dele (Casa Maldita, 2021, que tem sessões mas deve sair), além de 
    títulos antigos muito assistidos. O mesmo título aparece em planos diferentes, gerando várias linhas por título,
    e há sessões repetidas (Pequeno assistiu Aventuras do Leãozinho duas vezes). O plano Básico não tem consumo de
    lançamentos e não aparece."""
    
    cursor.execute("""
        SELECT t.nome AS titulo, t.ano_lancamento, pl.nome AS plano, COUNT(*) AS sessoes
        FROM VISUALIZACAO_AGREGADA v
        JOIN TITULO t ON t.id_titulo = v.id_titulo
        JOIN PLANO pl ON pl.id_plano = v.id_plano
        WHERE t.ano_lancamento >= 2022
        GROUP BY t.nome, t.ano_lancamento, pl.nome
        ORDER BY t.ano_lancamento DESC, t.nome, sessoes DESC;""")
    return cursor.fetchall()

def c8(cursor, conexao):

    """Consulta os filmes mais salvos em perfis KIDS. Projeta o nome do filme e o número de vezes em que foi salvo.
    Há perfis kids (Kids Ana e Pequeno) e adultos salvando títulos. Corrida Mortal é o mais salvo no total (4 vezes),
    mas por nenhum perfil kids, então testa o filtro. Planeta Azul foi salvo por um perfil kids e por um adulto, e só
    o salvamento kids conta. Aventuras do Leãozinho foi salvo por dois perfis kids, e Mistério Esquecido nunca foi 
    salvo."""
    
    cursor.execute("""
        SELECT t.nome AS titulo, COUNT(*) AS vezes_salvo
        FROM TITULO t
        JOIN MINHA_LISTA ml ON ml.id_titulo = t.id_titulo
        JOIN PERFIL p       ON p.id_perfil  = ml.id_perfil
        WHERE p.eh_kids = TRUE
        GROUP BY t.nome
        ORDER BY vezes_salvo DESC, t.nome;""")
    return cursor.fetchall()

def c9(cursor, conexao):

    """Consulta os perfis que reproduziram filmes com classificação indicativa acima daquela proposta pelo perfil. 
    Projeta o nome do perfil, sua classificação indicativa, o nome do filme e a classificação indicativa do filme.
    Há violações de tipos diferentes: um perfil kids com limite 10 que assistiu a um título 14 (Kids Ana) e um perfil
    restrito de 14 que assistiu a um título 18 (Bruno Jr). Também há casos de igualdade entre limite e classificação 
    (Gabi 12/12, Carla 16/16, Bruno Jr 14/14), que não são violação, e perfis sem restrição (limite 18), que nunca 
    violam."""
    
    cursor.execute("""
        SELECT p.nome_perfil, p.classificacao_max, t.nome AS titulo, t.classificacao_etaria
        FROM HISTORICO_VISUALIZACAO h
        JOIN PERFIL p ON p.id_perfil = h.id_perfil
        JOIN TITULO t ON t.id_titulo = h.id_titulo
        WHERE t.classificacao_etaria > p.classificacao_max
        ORDER BY p.nome_perfil;""")
    return cursor.fetchall()

def c10(cursor, conexao):

    """Consulta os filmes que foram salvos na tabela MINHA_LISTA por um perfil, mas que o perfil nunca assistiu. 
    Projeta o nome do perfil, o título do filme e a data de inclusão na lista. Cada título salvo cai em uma
    situação diferente: nunca aberto (Ana, com três títulos), abandonado no meio (Bruno e Carla), concluído 
    (Kids Ana e Gabi) e salvo por um perfil sem nenhuma sessão (Hugo). O mesmo título pode aparecer para um perfil
    e não para outro (Corrida Mortal aparece para Ana e Carla, mas não para Bruno e Bruno Jr), o que verifica que a
    checagem é feita por perfil e não globalmente."""
    
    cursor.execute("""
        SELECT p.nome_perfil, t.nome AS titulo, ml.data_inclusao
        FROM MINHA_LISTA ml
        JOIN PERFIL p ON p.id_perfil = ml.id_perfil
        JOIN TITULO t ON t.id_titulo = ml.id_titulo
        WHERE NOT EXISTS (SELECT 1
                        FROM HISTORICO_VISUALIZACAO h
                        WHERE h.id_perfil = ml.id_perfil
                            AND h.id_titulo = ml.id_titulo)
        ORDER BY p.nome_perfil, ml.data_inclusao;""")
    return cursor.fetchall()