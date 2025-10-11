CREATE TABLE dimtempo (
    tempo_id INT PRIMARY KEY,
    data DATE,
    ano INT,
    trimestre INT,
    mes INT,
    nomemes VARCHAR(20),
    dia INT,
    diasemana INT,
    nomediasemana VARCHAR(20),
    fimsemana BOOLEAN
);

CREATE TABLE dimcliente (
    cliente_id INT PRIMARY KEY,
    nomecompleto VARCHAR(255),
    email VARCHAR(100),
    telefone VARCHAR(50),
    tipopessoa VARCHAR(50)
);

CREATE TABLE dimproduto (
    produto_id INT PRIMARY KEY,
    nome VARCHAR(255),
    numero VARCHAR(25),
    cor VARCHAR(25),
    categoria VARCHAR(50),
    subcategoria VARCHAR(50)
);

CREATE TABLE dimlocalizacao (
    localizacao_id INT PRIMARY KEY,
    codigopaisregiao VARCHAR(50),
    provinciaestado VARCHAR(50),
    cidade VARCHAR(50),
    codigopostal VARCHAR(15)
);

CREATE TABLE dimvendedor (
    vendedor_id INT PRIMARY KEY,
    nomecompleto VARCHAR(255),
    cargo VARCHAR(100),
    genero VARCHAR(10)
);

CREATE TABLE factvendas (
    factvendas_id SERIAL PRIMARY KEY,
    tempo_id INT REFERENCES dimtempo(tempo_id),
    cliente_id INT REFERENCES dimcliente(cliente_id),
    produto_id INT REFERENCES dimproduto(produto_id),
    faturalocalizacao_id INT REFERENCES dimlocalizacao(localizacao_id),
    entregalocalizacao_id INT REFERENCES dimlocalizacao(localizacao_id),
    vendedor_id INT REFERENCES dimvendedor(vendedor_id),

    quantidadevendida INT,
    precounitario NUMERIC(10, 2),
    valortotalvenda NUMERIC(10, 2),
    desconto NUMERIC(10, 2),
    custototalproduto NUMERIC(10, 2)
);

GRANT ALL PRIVILEGES ON TABLE dimtempo, dimcliente, dimproduto, dimlocalizacao, dimvendedor, factvendas TO sis_etl;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO sis_etl;