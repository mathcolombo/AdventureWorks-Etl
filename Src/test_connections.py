from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config import get_adventure_works_engine, get_dw_engine

def test_connections(engine, database_name):
    try:
        print(f"Tentando conectar ao banco de dados: {database_name}...")
        with engine.connect() as connection:
            if 'mssql' in str(engine.url):
                connection.execute(text("SELECT 1;"))
            elif 'postgresql' in str(engine.url):
                connection.execute(text("SELECT 1;"))
            
        print(f"Conexão com o {database_name} estabelecida com sucesso!")
        return True
    except SQLAlchemyError as e:
        print(f"Falha na conexão com o {database_name}.")
        print(f"Erro: {e}")
        return False


if __name__ == "__main__":
    aw_engine = get_adventure_works_engine()
    test_aw = test_connections(aw_engine, "AdventureWorks")
    
    print("\n" + "-"*30 + "\n")

    dw_engine = get_dw_engine()
    test_dw = testar_conexao(dw_engine, "Data Warehouse (PostgreSQL)")

    if test_aw and test_dw:
        print("\nTodas as conexões estão a funcionar. Podemos continuar a ETL!")
    else:
        print("\nPor favor, revise as suas credenciais e a configuração em config.py.")