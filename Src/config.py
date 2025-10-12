from sqlalchemy import create_engine

# Conexão com o OLTP - SQL Server (AdventureWorks)
def get_adventure_works_engine():
    driver = 'ODBC Driver 17 for SQL Server'
    server = 'DESKTOP-R175G95'
    database = 'AdventureWorks2019'

    adventure_works_conn_str = (
        f"DRIVER={driver};"
        f"SERVER={server};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
    )
    return create_engine(f"mssql+pyodbc:///?odbc_connect={adventure_works_conn_str}")

# Conexão com o Data Warehouse - PostgreSQL
def get_dw_engine():
    user = 'sis_etl'
    password = 'Etl-123'
    host = 'localhost'
    port = '5432'
    database = 'datawarehouse'
    return create_engine(f"postgresql://{user}:{password}@{host}:{port}/{database}")