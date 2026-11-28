import psycopg2
from Inicializacoes import conecta_bd, cursor_bd

conexao = conecta_bd()
cursor = cursor_bd(conexao)

cursor.execute("""

CREATE TABLE IF NOT EXISTS PLANO (
    id_plano INT NOT NULL PRIMARY KEY,
    nome VARCHAR(50) NOT NULL UNIQUE,
    valor_mensal DECIMAL(6,2) NOT NULL CHECK (valor_mensal > 0),
    max_telas INT NOT NULL CHECK (max_telas BETWEEN 1 AND 10),
    resolucao_max VARCHAR(10) NOT NULL CHECK (resolucao_max IN ('HD', 'FHD', '4K_UHD'))
);

CREATE TABLE IF NOT EXISTS USUARIO (
    id_usuario INT NOT NULL PRIMARY KEY,
    email VARCHAR(150) NOT NULL UNIQUE,
    senha_hash VARCHAR(255) NOT NULL,
    nome_titular VARCHAR(100) NOT NULL,
    data_cadastro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status_assinatura VARCHAR(20) NOT NULL CHECK (status_assinatura IN ('ATIVA', 'CANCELADA', 'SUSPENSA')),
    id_plano INT NOT NULL,
    FOREIGN KEY (id_plano) REFERENCES PLANO(id_plano)
);

CREATE TABLE IF NOT EXISTS PERFIL (
    id_perfil INT NOT NULL PRIMARY KEY,
    id_usuario INT NOT NULL,
    nome_perfil VARCHAR(50) NOT NULL,
    eh_kids BOOLEAN NOT NULL DEFAULT FALSE,
    classificacao_max INT NOT NULL CHECK (classificacao_max IN (0, 10, 12, 14, 16, 18)),
    idioma_preferido VARCHAR(10) NOT NULL DEFAULT 'pt-BR',
    UNIQUE (id_usuario, nome_perfil),
    FOREIGN KEY (id_usuario) REFERENCES USUARIO(id_usuario)
);

CREATE TABLE IF NOT EXISTS GENERO (
    id_genero INT NOT NULL PRIMARY KEY,
    nome VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS TITULO (
    id_titulo INT NOT NULL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    sinopse TEXT NOT NULL,
    ano_lancamento INT NOT NULL CHECK (ano_lancamento >= 1895),
    classificacao_etaria INT NOT NULL CHECK (classificacao_etaria IN (0, 10, 12, 14, 16, 18)),
    duracao_minutos INT NOT NULL CHECK (duracao_minutos > 0)
);

CREATE TABLE IF NOT EXISTS TITULO_GENERO (
    id_titulo INT NOT NULL,
    id_genero INT NOT NULL,
    PRIMARY KEY (id_titulo, id_genero),
    FOREIGN KEY (id_titulo) REFERENCES TITULO(id_titulo),
    FOREIGN KEY (id_genero) REFERENCES GENERO(id_genero)
);

CREATE TABLE IF NOT EXISTS MINHA_LISTA (
    id_perfil INT NOT NULL,
    id_titulo INT NOT NULL,
    data_inclusao TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_perfil, id_titulo),
    FOREIGN KEY (id_perfil) REFERENCES PERFIL(id_perfil),
    FOREIGN KEY (id_titulo) REFERENCES TITULO(id_titulo)
);

CREATE TABLE IF NOT EXISTS HISTORICO_VISUALIZACAO (
    id_historico BIGINT NOT NULL PRIMARY KEY,
    id_perfil INT NOT NULL,
    id_titulo INT NOT NULL,
    data_hora_inicio TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    segundos_assistidos INT NOT NULL DEFAULT 0 CHECK (segundos_assistidos >= 0),
    concluido BOOLEAN NOT NULL DEFAULT FALSE,
    FOREIGN KEY (id_perfil) REFERENCES PERFIL(id_perfil),
    FOREIGN KEY (id_titulo) REFERENCES TITULO(id_titulo)
);


""")

