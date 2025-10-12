### **Descrição do Projeto**

Este projeto de **ETL (Extração, Transformação e Carga)** foi desenvolvido para construir um **Data Warehouse** multi-dimensional. O objetivo é transformar os dados de vendas de uma base de dados transacional, a **AdventureWorks**, em um formato otimizado para análise e relatórios de negócio.

---

### **1. Proposta de Solução 🌟**

Para este projeto, focamos no domínio de **Vendas**, um dos domínios mais ricos da base de dados AdventureWorks. A solução é baseada em um modelo dimensional **esquema estrela**, que é simples e eficiente para análise.

* **Tabela de Fatos (`factvendas`)**: A tabela principal. Armazena métricas quantitativas de vendas (quantidade, preço, valor total) e chaves estrangeiras que se conectam a diversas tabelas de dimensão.
* **Tabelas de Dimensão**: Fornecem o contexto para as vendas, respondendo a perguntas de negócio como *quem*, *o quê*, *quando* e *onde*. Incluem:
    * ⏰ **Tempo:** Para analisar vendas por dia, mês e ano.
    * 🧑‍🤝‍🧑 **Cliente:** Para entender o desempenho por cliente.
    * 📦 **Produto:** Para avaliar o desempenho de cada produto.
    * 🗺️ **Localização:** Para visualizar vendas por cidade, estado e país (incluindo as localizações de fatura e entrega).
    * 🤝 **Vendedor:** Para avaliar as vendas por cada membro da equipa.

---

### **2. Tecnologias Utilizadas 🛠️**

* **Fonte de Dados (OLTP):** Microsoft SQL Server (base de dados de exemplo AdventureWorks2019).
* **Destino (Data Warehouse):** PostgreSQL.
* **Pipeline de ETL:** Python, com as bibliotecas `pandas` e `SQLAlchemy`.

---

### **3. O Processo de ETL ⚙️**

O pipeline de dados foi desenhado para ser robusto e eficiente, seguindo as três fases do processo ETL.

#### **Extração (Extract) 📥**
Nesta fase, os dados brutos de clientes, produtos, localizações e vendas são extraídos diretamente das tabelas do AdventureWorks usando consultas SQL em Python.

#### **Transformação (Transform) 🔬**
Os dados brutos são limpos e preparados para o Data Warehouse. O `pandas` é utilizado para padronizar nomes de colunas, calcular métricas de negócio (como o custo total do produto) e gerar a tabela de dimensão de tempo.

#### **Carga (Load) 📦**
Os dados transformados são carregados nas tabelas de dimensão e de fatos do PostgreSQL. A ordem de carga é crucial: as dimensões são populadas primeiro para que a tabela de fatos possa carregar as chaves estrangeiras corretamente, garantindo a integridade do modelo.

---

### **4. Indicadores de Desempenho (KPIs) 📈**

O Data Warehouse permite a análise de 10 indicadores de negócio essenciais, calculados com base nas tabelas populadas. Esses KPIs permitem monitorizar o desempenho das vendas e extrair insights valiosos.

1. **Receita Total:** A soma de todas as vendas realizadas.
2. **Quantidade Total de Produtos Vendidos:** O volume total de itens comercializados.
3. **Número Total de Transações de Venda:** A contagem de vendas únicas.
4. **Ticket Médio por Venda:** A receita total dividida pelo número de transações.
5. **Margem de Lucro Bruta:** A receita menos o custo dos produtos vendidos.
6. **Vendas por Região:** Receita agregada por país, estado ou cidade.
7. **Vendas por Categoria de Produto:** Receita por categoria de produto.
8. **Crescimento de Vendas (Mês a Mês):** Comparação da receita do mês atual com o mês anterior.
9. **Cliente com Maior Receita:** Identificação do cliente que mais gerou receita.
10. **Produto Mais Vendido:** Identificação do produto com a maior quantidade de vendas.