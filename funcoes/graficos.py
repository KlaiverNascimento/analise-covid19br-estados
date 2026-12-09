import pandas as pd
import matplotlib.pyplot as plt

def grafico_top5_obitos_estados(df, caminho_saida=None):
    """Exibe um gráfico de barras horizontais com os 5 estados com mais óbitos.

    Parâmetros:
        df (pd.DataFrame): deve conter as colunas NME_ESTADO_OCORRIDO (nome do estado)
            e MAX_NUM_OBITO (número de óbitos), como retornado por consulta_rank_top_5.
        caminho_saida (str, opcional): caminho para exportar o gráfico em PNG.
    """
    fig, ax = plt.subplots(figsize=(9, 5))

    valores = df["MAX_NUM_OBITO"]
    barras = ax.barh(df["NME_ESTADO_OCORRIDO"], valores, align='center', color='#A93226')
    ax.yaxis.set_inverted(True)
    ax.set_xlabel('Número de óbitos')
    ax.set_title('Top 5 estados brasileiros com maior número de óbitos por COVID-19 (2020–2023)')
    ax.grid(axis='x', linestyle='--', alpha=0.25)
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.bar_label(barras, labels=[f'{valor:,.0f}'.replace(',', '.') for valor in valores], padding=4)

    plt.tight_layout()
    if caminho_saida:
        fig.savefig(caminho_saida, dpi=150, bbox_inches='tight')
    plt.show()

def grafico_top10_obitos_estados(df, caminho_saida=None):
    """Exibe um gráfico de barras horizontais com os 10 estados com mais óbitos.

    Parâmetros:
        df (pd.DataFrame): deve conter as colunas NME_ESTADO_OCORRIDO (nome do estado)
            e MAX_NUM_OBITO (número de óbitos), como retornado por consulta_rank_top_10.
        caminho_saida (str, opcional): caminho para exportar o gráfico em PNG.
    """
    fig, ax = plt.subplots(figsize=(9, 6))

    valores = df["MAX_NUM_OBITO"]
    barras = ax.barh(df["NME_ESTADO_OCORRIDO"], valores, align='center', color='#A93226')
    ax.yaxis.set_inverted(True)
    ax.set_xlabel('Número de óbitos')
    ax.set_title('Top 10 estados brasileiros com maior número de óbitos por COVID-19 (2020–2023)')
    ax.grid(axis='x', linestyle='--', alpha=0.25)
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.bar_label(barras, labels=[f'{valor:,.0f}'.replace(',', '.') for valor in valores], padding=4)

    plt.tight_layout()
    if caminho_saida:
        fig.savefig(caminho_saida, dpi=150, bbox_inches='tight')
    plt.show()

def grafico_top_obitos_por_anos(df, caminho_saida=None):
    """Exibe um gráfico de barras horizontais com o total de óbitos por ano.

    Parâmetros:
        df (pd.DataFrame): deve conter as colunas ANO (ano em texto, 'YYYY')
            e SOMA_NUM_OBITO (total de óbitos no ano), como retornado por consulta_extracao_ano.
        caminho_saida (str, opcional): caminho para exportar o gráfico em PNG.
    """
    fig, ax = plt.subplots(figsize=(9, 5))

    valores = df["SOMA_NUM_OBITO"]
    cores = ['#A93226' if valor == valores.max() else '#D5B7B2' for valor in valores]
    barras = ax.barh(df["ANO"], valores, align='center', color=cores)
    ax.yaxis.set_inverted(True)
    ax.set_xlabel('Número de óbitos')
    ax.set_title('Total de óbitos por COVID-19 em cada ano (2020–2023)')
    ax.grid(axis='x', linestyle='--', alpha=0.25)
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.bar_label(barras, labels=[f'{valor:,.0f}'.replace(',', '.') for valor in valores], padding=4)

    plt.tight_layout()
    if caminho_saida:
        fig.savefig(caminho_saida, dpi=150, bbox_inches='tight')
    plt.show()