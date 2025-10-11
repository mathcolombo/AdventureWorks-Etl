from sqlalchemy import create_engine

# Conexão com o OLTP - SQL Server (AdventureWorks)
def get_adventure_works_engine():
    adventure_works_conn_str = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-R175G95;"
        "DATABASE=AdventureWorks2019;"
        "Trusted_Connection=yes;"
    )
    return create_engine(f"mssql+pyodbc:///?odbc_connect={adventure_works_conn_str}")

# Conexão com o Data Warehouse - PostgreSQL
def get_dw_engine():
    return create_engine('postgresql://sis_etl:Etl-123@localhost:5432/datawarehouse')