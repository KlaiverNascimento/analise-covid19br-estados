# analise-covid19br-estados

Projeto de análise de dados focado na evolução de casos e na taxa de mortalidade por COVID-19 nos estados brasileiros (2020–2023), utilizando **Python (Pandas/NumPy)**, **SQLite** e **Matplotlib** a partir de arquivos locais (sem dependência de APIs externas).

Além da prática técnica de limpeza, modelagem relacional e visualização de dados, o estudo busca preservar a memória do impacto humano e social desse período por meio de registros públicos e transparência analítica.

## Fonte dos Dados

Os dados históricos por estado são provenientes do repositório público mantido por Wesley Cota: [wcota/covid19br](https://github.com/wcota/covid19br).

## Tecnologias

- **Python 3** com **Pandas** e **NumPy** para leitura, limpeza e cálculos.
- **SQLite** (via `sqlite3` e `pandas.to_sql`) para armazenamento local da camada ODS e da *View* de tratamento.
- **Matplotlib** para a visualização dos resultados.
- **Jupyter Notebook** para o fluxo de tratamento de dados.

## Estrutura e Fluxo do Projeto

O fluxo está sendo organizado de forma modular para separar tratamento, armazenamento/regras em SQL e visualização:

```
analise-covid19br-estados/
├── fontes/                       # CSV bruto (cases-brazil-states.csv)
├── funcoes/
│   ├── calculos.py               # Função porcentagem_regional
│   ├── consultas.py              # Consultas à tabela ODS e à View
│   └── graficos.py               # Funções de gráficos (Matplotlib)
├── projeto-principal/
│   └── 01_tratamento_dados.ipynb # Tratamento e carga no SQLite
├── .analise-grafica/
│   ├── 02_analise_grafica_covid.ipynb  # Análise gráfica
│   └── imagens/                  # Gráficos exportados do notebook
├── .vscode/
│   └── settings.json             # Conexão do SQLTools com o SQLite
├── database/
│   └── covid19br.db              # Banco SQLite (tabela ODS_COVID_ESTADOS e View)
└── sql/
    └── VW_COVID_ESTADOS_TRATADA.sql  # View de tratamento (piso em zero e flag)
```

- **Fonte de dados (`fontes/`):** Armazena o arquivo CSV bruto original, mantido intacto para garantir rastreabilidade e reprodutibilidade.
- **Funções de cálculo (`funcoes/calculos.py`):** Contém a função `porcentagem_regional`, que calcula um percentual quando `total > 0`, aplica arredondamento e retorna o resultado.
- **Consultas (`funcoes/consultas.py`):** Reúne consultas SQL executadas com Pandas sobre uma conexão SQLite, retornando os resultados em DataFrames.
- **Gráficos (`funcoes/graficos.py`):** Funções que recebem os DataFrames das consultas e exibem gráficos de barras horizontais com Matplotlib.
- **Tratamento e carga (Notebook):** Seleciona as colunas relevantes, aplica a padronização de nomenclatura com prefixos (`DAT_`, `NME_`, `NUM_`), remove a linha agregada `TOTAL` misturada à coluna de estados para evitar dupla contagem, faz uma primeira inspeção estatística com `describe()` nas colunas de óbitos e grava a base limpa na camada **ODS** do SQLite.
- **Modelagem e regras no banco (SQLite):** Armazena os dados tratados localmente e aplica as regras de ajuste de valores negativos pela *View* `VW_COVID_ESTADOS_TRATADA` (piso em zero e *flag* de ajuste).
- **Visualização (Matplotlib):** Consome os dados já tratados e estruturados para gerar os gráficos analíticos de ranking e evolução por ano.

## Consultas disponíveis

As funções de `funcoes/consultas.py` recebem uma conexão com o banco e consultam a tabela `ODS_COVID_ESTADOS`:

- `consulta_completa(conn)`: retorna todas as colunas e linhas da tabela.
- `consulta_maxima(conn)`: retorna o maior valor de óbitos acumulados registrado para cada estado, em ordem decrescente.
- `consulta_count(conn)`: retorna a contagem de linhas da tabela.
- `consulta_rank_top_5(conn)` e `consulta_rank_top_10(conn)`: retornam os 5 e os 10 estados com mais óbitos, a partir da View `VW_COVID_ESTADOS_TRATADA`.
- `consulta_extracao_ano(conn)`: soma os óbitos novos por ano, a partir da View.

O notebook de tratamento usa `consulta_maxima(conn)` logo após a carga da tabela. A análise gráfica (`.analise-grafica/`) importa as consultas e as funções de gráficos para gerar os resultados.

## Resultados Gráficos

Os gráficos foram gerados pelo notebook `.analise-grafica/02_analise_grafica_covid.ipynb` a partir das consultas SQLite e das funções do módulo `funcoes/graficos.py`.

### Top 5 estados com maior número de óbitos

![Cinco estados brasileiros com maior número de óbitos](.analise-grafica/imagens/top_5_obitos_estados.png)

### Top 10 estados com maior número de óbitos

![Dez estados brasileiros com maior número de óbitos](.analise-grafica/imagens/top_10_obitos_estados.png)

### Total de óbitos por ano (2020–2023)

![Total de óbitos por COVID-19 em cada ano](.analise-grafica/imagens/total_obitos_por_ano.png)

Os óbitos se concentram em 2021, com mais de 400 mil registros, seguido por 2020, com cerca de 195 mil. Em 2022 o total cai para cerca de 75 mil e, em 2023, o período da base termina em março, por isso a barra é bem menor.

## Modelo de Dados (Camada ODS)

A tabela `ODS_COVID_ESTADOS`, no arquivo `database/covid19br.db`, contém os registros diários por estado, já tratados:

| Coluna | Tipo | Origem no CSV | Descrição |
| --- | --- | --- | --- |
| `DAT_OCORRIDO` | TEXT | `date` | Data do registro (`AAAA-MM-DD`) |
| `NME_REGIAO_OCORRIDO` | TEXT | `country` | Região/país do registro |
| `NME_ESTADO_OCORRIDO` | TEXT | `state` | Sigla do estado |
| `NUM_NOVO_OBITO` | INTEGER | `newDeaths` | Óbitos novos no dia |
| `NUM_OBITO` | INTEGER | `deaths` | Óbitos acumulados |
| `NUM_NOVOS_CASOS` | INTEGER | `newCases` | Casos novos no dia |
| `NUM_TOTAL_CASOS` | INTEGER | `totalCases` | Casos acumulados |
| `NUM_OBITOS_100K_HABITANTES` | REAL | `deaths_per_100k_inhabitants` | Óbitos acumulados por 100 mil habitantes |

Na carga atual, a tabela possui **29.724 linhas**, **27 estados/unidades** distintos e período de **25/02/2020 a 18/03/2023**.

## View de Tratamento (`VW_COVID_ESTADOS_TRATADA`)

A view, definida em `sql/VW_COVID_ESTADOS_TRATADA.sql` e criada pelo notebook após a carga, expõe a `ODS_COVID_ESTADOS` com as seguintes regras:

- `NUM_NOVO_OBITO` e `NUM_NOVOS_CASOS`: valores nulos ou negativos (revisões retroativas) são ajustados para `0`.
- `NUM_OBITO`: valores nulos são substituídos por `0`.
- `FLG_AJUSTE_NEGATIVO`: `S` quando `NUM_NOVO_OBITO` ou `NUM_NOVOS_CASOS` é negativo no registro original; `N` caso contrário.

Na carga atual, a view marca **140** registros com `FLG_AJUSTE_NEGATIVO = 'S'`.

## Como Executar

1. Instale as dependências: `pip install pandas numpy matplotlib`.
2. Abra `projeto-principal/01_tratamento_dados.ipynb` com o diretório de trabalho em `projeto-principal/` (os caminhos para os arquivos e para os módulos são relativos).
3. Execute as células em ordem. O notebook regrava a tabela `ODS_COVID_ESTADOS` a cada execução (`if_exists="replace"`) e recria a view `VW_COVID_ESTADOS_TRATADA`. As consultas podem ser chamadas separadamente usando a conexão `conn` criada no notebook.
4. Abra `.analise-grafica/02_analise_grafica_covid.ipynb` e execute as células em ordem para consultar os dados, visualizar os gráficos e exportar as imagens em `.analise-grafica/imagens/`.

## Status do Projeto

- [x] Seleção e renomeação das colunas com padrão de prefixos.
- [x] Remoção da linha agregada `TOTAL`.
- [x] Carga da camada ODS no SQLite (`ODS_COVID_ESTADOS`).
- [x] Criação de funções para consultar a tabela, contar registros e obter o máximo de óbitos por estado.
- [x] Tratamento de valores negativos oriundos de revisões retroativas via View `VW_COVID_ESTADOS_TRATADA` (piso em zero e *flag* `FLG_AJUSTE_NEGATIVO`).
- [x] Consultas de ranking (top 5 e top 10 estados) e de óbitos por ano.
- [x] Documentação das funções de `funcoes/` com docstrings.
- [x] Funções de gráficos de barras (`funcoes/graficos.py`) para ranking de estados e óbitos por ano.
- [x] Padronização visual dos gráficos com cores, rótulos e grades.
- [x] Exportação dos gráficos Top 5, Top 10 e total de óbitos por ano.
- [x] Ajuste da função `porcentagem_regional` para retornar o resultado arredondado.
- [x] Análise gráfica concluída no notebook `.analise-grafica/02_analise_grafica_covid.ipynb`.

## Principais Resultados

- São Paulo apresenta o maior número acumulado de óbitos entre os estados.
- Rio de Janeiro, Minas Gerais, Paraná e Rio Grande do Sul completam o Top 5.
- 2021 foi o ano com maior quantidade de óbitos no período analisado.
- A barra de 2023 representa apenas os registros disponíveis de janeiro a março.
- Os registros negativos identificados como revisões retroativas foram ajustados na view sem apagar os dados da tabela ODS.