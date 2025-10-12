import pandas as pd
from transformations import (
    transform_dim_tempo,
    transform_dim_cliente,
    transform_dim_produto,
    transform_dim_localizacao,
    transform_dim_vendedor,
    transform_fact_vendas
)
from config import get_dw_engine

def load_data_to_dw(df: pd.DataFrame, table_name: str, if_exists_option='append'):
    print(f"Carregando dados para a tabela '{table_name}'...")

    dw_engine = get_dw_engine()
    df.to_sql(table_name, dw_engine, if_exists=if_exists_option, index=False)
    
    print(f"Dados da tabela '{table_name}' carregados com sucesso!")

def run_full_etl():
    print("Iniciando o processo de ETL completo...")

    # Dimensões
    df_tempo = transform_dim_tempo()
    load_data_to_dw(df_tempo, 'dimtempo')
    
    df_cliente = transform_dim_cliente()
    load_data_to_dw(df_cliente, 'dimcliente')
    
    df_produto = transform_dim_produto()
    load_data_to_dw(df_produto, 'dimproduto')
    
    df_localizacao = transform_dim_localizacao()
    load_data_to_dw(df_localizacao, 'dimlocalizacao')

    df_vendedor = transform_dim_vendedor()
    load_data_to_dw(df_vendedor, 'dimvendedor')

    # Fato
    print("\nIniciando a carga da tabela de fatos...")
    df_fact_vendas = transform_fact_vendas()
    load_data_to_dw(df_fact_vendas, 'factvendas')

    print("Processo de ETL concluído. Data Warehouse pronto para análise!")