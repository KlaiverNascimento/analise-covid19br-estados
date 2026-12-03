import pandas as pd
import matplotlib.pyplot as plt

def grafico_top5_obitos_estados(df):
    """Exibe um gráfico de barras horizontais com os 5 estados com mais óbitos.

    Parâmetros:
        df (pd.DataFrame): deve conter as colunas NME_ESTADO_OCORRIDO (nome do estado)
            e MAX_NUM_OBITO (número de óbitos), como retornado por consulta_rank_top_5.
    """
    fig, ax = plt.subplots()


    ax.barh(df["NME_ESTADO_OCORRIDO"], df["MAX_NUM_OBITO"], align='center')
    ax.yaxis.set_inverted(True)  
    ax.set_xlabel('Número de óbitos')
    ax.set_title('Top 5 estados brasileiros com maior número de óbitos por COVID-19 (2020–2023)')

    plt.show() 

def grafico_top10_obitos_estados(df):
    """Exibe um gráfico de barras horizontais com os 10 estados com mais óbitos.

    Parâmetros:
        df (pd.DataFrame): deve conter as colunas NME_ESTADO_OCORRIDO (nome do estado)
            e MAX_NUM_OBITO (número de óbitos), como retornado por consulta_rank_top_10.
    """
    fig, ax = plt.subplots()

    ax.barh(df["NME_ESTADO_OCORRIDO"], df["MAX_NUM_OBITO"], align='center')
    ax.yaxis.set_inverted(True)  
    ax.set_xlabel('Número de óbitos')
    ax.set_title('Top 10 estados brasileiros com maior número de óbitos por COVID-19 (2020–2023)')

    plt.show()    

def grafico_top_obitos_por_anos(df):
    """Exibe um gráfico de barras horizontais com o total de óbitos por ano.

    Parâmetros:
        df (pd.DataFrame): deve conter as colunas ANO (ano em texto, 'YYYY')
            e SOMA_NUM_OBITO (total de óbitos no ano), como retornado por consulta_extracao_ano.
    """
    fig, ax = plt.subplots()
    ax.barh(df["ANO"], df["SOMA_NUM_OBITO"], align='center')
    ax.yaxis.set_inverted(True)  
    ax.set_xlabel('Número de óbitos')
    ax.set_title('Total de óbitos por COVID-19 em cada ano (2020–2023)')

    plt.show()    