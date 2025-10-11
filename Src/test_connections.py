from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config import get_adventure_works_engine, get_dw_engine

def testar_conexao(engine, nome_banco):
    try:
        print(f"Tentando conectar ao banco de dados: {nome_banco}...")
        with engine.connect() as connection:
            if 'mssql' in str(engine.url):
                connection.execute(text("SELECT 1;"))
            elif 'postgresql' in str(engine.url):
                connection.execute(text("SELECT 1;"))
            
        print(f"✅ Conexão com o {nome_banco} estabelecida com sucesso!")
        return True
    except SQLAlchemyError as e:
        print(f"❌ Falha na conexão com o {nome_banco}.")
        print(f"Erro: {e}")
        return False


if __name__ == "__main__":
    aw_engine = get_adventure_works_engine()
    test_aw = testar_conexao(aw_engine, "AdventureWorks")
    
    print("\n" + "-"*30 + "\n")

    dw_engine = get_dw_engine()
    test_dw = testar_conexao(dw_engine, "Data Warehouse (PostgreSQL)")

    if test_aw and test_dw:
        print("\n🎉 Todas as conexões estão a funcionar. Podemos continuar a ETL!")
    else:
        print("\n⚠️ Por favor, revise as suas credenciais e a configuração em config.py.")