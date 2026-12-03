import pandas as pd


##Aqui estou fazendo uma consulta básica de dados da tabela completa
def consulta_completa(conn):
    """Retorna todos os registros da tabela ODS_COVID_ESTADOS.

    Parâmetros:
        conn (sqlite3.Connection): conexão com o banco covid19br.db.

    Retorno:
        pd.DataFrame: todas as colunas e linhas da tabela.
    """
    query_completa = """
    SELECT * FROM
    ODS_COVID_ESTADOS;"""
    return pd.read_sql_query(query_completa, conn)

def consulta_maxima(conn):
    """Retorna o maior NUM_OBITO registrado por estado, ordenado do maior para o menor.

    Parâmetros:
        conn (sqlite3.Connection): conexão com o banco covid19br.db.

    Retorno:
        pd.DataFrame: colunas NME_ESTADO_OCORRIDO e TOTAL_OBITOS.
    """
    query_maximo_obito = """
    SELECT
    NME_ESTADO_OCORRIDO,
    MAX(NUM_OBITO) AS TOTAL_OBITOS
    FROM ODS_COVID_ESTADOS
    GROUP BY NME_ESTADO_OCORRIDO
    ORDER BY TOTAL_OBITOS DESC;"""
    return pd.read_sql_query(query_maximo_obito, conn)


def consulta_count(conn):
    """Conta o total de linhas da tabela ODS_COVID_ESTADOS, para verificar o conteúdo carregado.

    Parâmetros:
        conn (sqlite3.Connection): conexão com o banco covid19br.db.

    Retorno:
        pd.DataFrame: uma linha com a coluna COUNT(*).
    """
    query_contagem = """
    SELECT COUNT(*)
    FROM ODS_COVID_ESTADOS; 
    """
    return pd.read_sql_query(query_contagem, conn)

def consulta_rank_top_5(conn):
    """Retorna os 5 estados com maior número de óbitos na view VW_COVID_ESTADOS_TRATADA.

    Parâmetros:
        conn (sqlite3.Connection): conexão com o banco covid19br.db.

    Retorno:
        pd.DataFrame: colunas MAX_NUM_OBITO e NME_ESTADO_OCORRIDO, ordenadas do maior para o menor.
    """
    query_rank_5 = """SELECT MAX(NUM_OBITO) as MAX_NUM_OBITO,
        NME_ESTADO_OCORRIDO
        FROM VW_COVID_ESTADOS_TRATADA
        GROUP BY NME_ESTADO_OCORRIDO
        ORDER BY MAX_NUM_OBITO DESC
        LIMIT 5; """
    return pd.read_sql_query(query_rank_5,conn) ##Aqui estou fazendo um rank com os cinco estados que obtiveram os maiores números de óbito 

def consulta_rank_top_10(conn):
    """Retorna os 10 estados com maior número de óbitos na view VW_COVID_ESTADOS_TRATADA.

    Parâmetros:
        conn (sqlite3.Connection): conexão com o banco covid19br.db.

    Retorno:
        pd.DataFrame: colunas MAX_NUM_OBITO e NME_ESTADO_OCORRIDO, ordenadas do maior para o menor.
    """
    query_rank_10 = """SELECT MAX(NUM_OBITO) as MAX_NUM_OBITO,
        NME_ESTADO_OCORRIDO
        FROM VW_COVID_ESTADOS_TRATADA
        GROUP BY NME_ESTADO_OCORRIDO
        ORDER BY MAX_NUM_OBITO DESC
        LIMIT 10; """
    return pd.read_sql_query(query_rank_10,conn) 

def consulta_extracao_ano(conn):
    """Soma os óbitos novos (NUM_NOVO_OBITO) por ano, a partir da view VW_COVID_ESTADOS_TRATADA.

    Parâmetros:
        conn (sqlite3.Connection): conexão com o banco covid19br.db.

    Retorno:
        pd.DataFrame: colunas ANO (texto 'YYYY', extraído de DAT_OCORRIDO) e SOMA_NUM_OBITO.
    """
    query_extracao_ano = """SELECT strftime('%Y', DAT_OCORRIDO) as ANO,
    SUM(NUM_NOVO_OBITO) AS SOMA_NUM_OBITO
    FROM VW_COVID_ESTADOS_TRATADA
    GROUP BY ANO;""" 
    return pd.read_sql_query(query_extracao_ano, conn)