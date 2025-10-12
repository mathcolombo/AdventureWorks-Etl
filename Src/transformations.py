import pandas as pd
from config import get_adventure_works_engine

def transform_dim_cliente():
    print("Extraindo e transformando dados para dimcliente...")

    aw_engine = get_adventure_works_engine()

    query = """
    SELECT DISTINCT
        c.CustomerID AS cliente_id,
        p.FirstName,
        p.LastName,
        ea.EmailAddress AS email,
        pp.PhoneNumber AS telefone,
        p.PersonType AS tipopessoa
    FROM Sales.Customer AS c
    JOIN Person.Person AS p ON c.PersonID = p.BusinessEntityID
    LEFT JOIN Person.EmailAddress AS ea ON c.PersonID = ea.BusinessEntityID
    LEFT JOIN Person.PersonPhone AS pp ON c.PersonID = pp.BusinessEntityID;
    """

    df_cliente = pd.read_sql(query, aw_engine)
    df_cliente['nomecompleto'] = df_cliente['FirstName'] + ' ' + df_cliente['LastName']
    df_dim_cliente = df_cliente[[
        'cliente_id', 'nomecompleto', 'email', 'telefone', 'tipopessoa'
    ]]

    print("Transformação de dimcliente concluída.")
    return df_dim_cliente

def transform_dim_produto():
    print("Extraindo e transformando dados para dimproduto...")

    aw_engine = get_adventure_works_engine()

    query = """
    SELECT DISTINCT
        p.ProductID AS produto_id,
        p.Name AS nome,
        p.ProductNumber AS numero,
        p.Color AS cor,
        psc.Name AS subcategoria,
        pc.Name AS categoria
    FROM Production.Product AS p
    LEFT JOIN Production.ProductSubcategory AS psc ON p.ProductSubcategoryID = psc.ProductSubcategoryID
    LEFT JOIN Production.ProductCategory AS pc ON psc.ProductCategoryID = pc.ProductCategoryID;
    """

    df_produto = pd.read_sql(query, aw_engine)
    df_dim_produto = df_produto[['produto_id', 'nome', 'numero', 'cor', 'subcategoria', 'categoria']]

    print("Transformação de dimproduto concluída.")
    return df_dim_produto

def transform_dim_localizacao():
    print("Extraindo e transformando dados para dimlocalizacao...")

    aw_engine = get_adventure_works_engine()

    query = """
    SELECT DISTINCT
        a.AddressID AS localizacao_id,
        sp.CountryRegionCode AS codigopaisregiao,
        sp.Name AS provinciaestado,
        a.City AS cidade,
        a.PostalCode AS codigopostal
    FROM Person.Address AS a
    JOIN Person.StateProvince AS sp ON a.StateProvinceID = sp.StateProvinceID;
    """

    df_localizacao = pd.read_sql(query, aw_engine)
    df_dim_localizacao = df_localizacao[['localizacao_id', 'codigopaisregiao', 'provinciaestado', 'cidade', 'codigopostal']]

    print("Transformação de dimlocalizacao concluída.")
    return df_dim_localizacao

def transform_dim_vendedor():
    print("Extraindo e transformando dados para dimvendedor...")

    aw_engine = get_adventure_works_engine()

    query = """
    SELECT DISTINCT
        sp.BusinessEntityID AS vendedor_id,
        p.FirstName,
        p.LastName,
        e.JobTitle AS cargo,
        e.Gender AS genero
    FROM Sales.SalesPerson AS sp
    JOIN HumanResources.Employee AS e ON sp.BusinessEntityID = e.BusinessEntityID
    JOIN Person.Person AS p ON e.BusinessEntityID = p.BusinessEntityID;
    """

    df_vendedor = pd.read_sql(query, aw_engine)
    df_vendedor['nomecompleto'] = df_vendedor['FirstName'] + ' ' + df_vendedor['LastName']
    df_dim_vendedor = df_vendedor[['vendedor_id', 'nomecompleto', 'cargo', 'genero']]

    print("Transformação de dimvendedor concluída.")
    return df_dim_vendedor

def transform_dim_tempo():
    print("Gerando dados para dimtempo...")

    start_date = '2011-01-01'
    end_date = '2025-12-31'
    dates = pd.date_range(start=start_date, end=end_date)

    df_tempo = pd.DataFrame(dates, columns=['data'])
    df_tempo['tempo_id'] = df_tempo['data'].dt.strftime('%Y%m%d').astype(int)
    df_tempo['ano'] = df_tempo['data'].dt.year
    df_tempo['trimestre'] = df_tempo['data'].dt.quarter
    df_tempo['mes'] = df_tempo['data'].dt.month
    df_tempo['nomemes'] = df_tempo['data'].dt.strftime('%B')
    df_tempo['dia'] = df_tempo['data'].dt.day
    df_tempo['diasemana'] = df_tempo['data'].dt.dayofweek + 1
    df_tempo['nomediasemana'] = df_tempo['data'].dt.strftime('%A')
    df_tempo['fimsemana'] = df_tempo['diasemana'].isin([6, 7])

    print("Geração de dimtempo concluída.")
    return df_tempo

def transform_fact_vendas():
    print("Extraindo e transformando dados para factvendas...")

    aw_engine = get_adventure_works_engine()

    query = """
    SELECT
        soh.OrderDate,
        soh.CustomerID AS cliente_id,
        sod.ProductID AS produto_id,
        sod.OrderQty AS quantidadevendida,
        sod.UnitPrice AS precounitario,
        sod.UnitPriceDiscount AS desconto,
        sod.LineTotal AS valortotalvenda,
        soh.SalesPersonID AS vendedor_id,
        fa.AddressID AS faturalocalizacao_id,
        sa.AddressID AS entregalocalizacao_id
    FROM Sales.SalesOrderHeader AS soh
    JOIN Sales.SalesOrderDetail AS sod ON soh.SalesOrderID = sod.SalesOrderID
    JOIN Person.Address AS fa ON soh.BillToAddressID = fa.AddressID
    JOIN Person.Address AS sa ON soh.ShipToAddressID = sa.AddressID
    WHERE soh.OrderDate IS NOT NULL
    """
    
    df_vendas = pd.read_sql(query, aw_engine)
    df_vendas['custototalproduto'] = (df_vendas['precounitario'] * (1 - df_vendas['desconto'])) * df_vendas['quantidadevendida']
    df_vendas['tempo_id'] = pd.to_datetime(df_vendas['OrderDate']).dt.strftime('%Y%m%d').astype(int)
    
    df_fact_vendas = df_vendas[[
        'tempo_id', 
        'cliente_id', 
        'produto_id', 
        'vendedor_id',
        'faturalocalizacao_id',
        'entregalocalizacao_id',
        'quantidadevendida', 
        'precounitario', 
        'desconto', 
        'valortotalvenda', 
        'custototalproduto'
    ]]

    print("Transformação de factvendas concluída.")
    return df_fact_vendas