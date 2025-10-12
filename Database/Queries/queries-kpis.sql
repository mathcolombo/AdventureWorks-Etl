-- 1. Receita Total
SELECT
    SUM(valortotalvenda) AS receita_total
FROM
    factvendas;

-- 2. Quantidade Total de Produtos Vendidos
SELECT
    SUM(quantidadevendida) AS quantidade_total_vendida
FROM
    factvendas;

-- 3. Número Total de Transações de Venda
SELECT
    COUNT(factvendas_id) AS numero_total_transacoes
FROM
    factvendas;

-- 4. Ticket Médio por Venda
SELECT
    SUM(valortotalvenda) / COUNT(factvendas_id) AS ticket_medio_por_venda
FROM
    factvendas;

-- 5. Margem de Lucro Bruta
SELECT
    SUM(valortotalvenda) - SUM(custototalproduto) AS margem_lucro_bruta
FROM
    factvendas;

-- 6. Vendas por Região
SELECT
    dl.provinciaestado,
    dl.cidade,
    SUM(fv.valortotalvenda) AS receita_total
FROM
    factvendas AS fv
JOIN
    dimlocalizacao AS dl ON fv.faturalocalizacao_id = dl.localizacao_id
GROUP BY
    dl.provinciaestado,
    dl.cidade
ORDER BY
    receita_total DESC;

-- 7. Vendas por Categoria de Produto
SELECT
    dp.categoria,
    dp.subcategoria,
    SUM(fv.valortotalvenda) AS receita_total
FROM
    factvendas AS fv
JOIN
    dimproduto AS dp ON fv.produto_id = dp.produto_id
GROUP BY
    dp.categoria,
    dp.subcategoria
ORDER BY
    receita_total DESC;

-- 8. Crescimento de Vendas (Mês a Mês)
WITH receita_mensal AS (
    SELECT
        dt.ano,
        dt.mes,
        dt.nomemes,
        SUM(fv.valortotalvenda) AS receita_mensal
    FROM
        factvendas AS fv
    JOIN
        dimtempo AS dt ON fv.tempo_id = dt.tempo_id
    GROUP BY
        dt.ano,
        dt.mes,
        dt.nomemes
),
receita_com_anterior AS (
    SELECT
        ano,
        mes,
        nomemes,
        receita_mensal,
        LAG(receita_mensal, 1, 0) OVER (ORDER BY ano, mes) AS receita_mes_anterior
    FROM
        receita_mensal
)
SELECT
    ano,
    nomemes,
    receita_mensal,
    receita_mes_anterior,
    ((receita_mensal - receita_mes_anterior) / NULLIF(receita_mes_anterior, 0)) * 100 AS crescimento_percentual
FROM
    receita_com_anterior
ORDER BY
    ano, mes;

-- 9. Cliente com Maior Receita
SELECT
    dc.nomecompleto,
    SUM(fv.valortotalvenda) AS receita_total
FROM
    factvendas AS fv
JOIN
    dimcliente AS dc ON fv.cliente_id = dc.cliente_id
GROUP BY
    dc.nomecompleto
ORDER BY
    receita_total DESC
LIMIT 10;

-- 10. Produto Mais Vendido (por Quantidade)
SELECT
    dp.nome,
    SUM(fv.quantidadevendida) AS quantidade_total
FROM
    factvendas AS fv
JOIN
    dimproduto AS dp ON fv.produto_id = dp.produto_id
GROUP BY
    dp.nome
ORDER BY
    quantidade_total DESC
LIMIT 10;