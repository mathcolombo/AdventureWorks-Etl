## 📈 Panorama Geral da Solução

Para este projeto, vamos focar no domínio de **Vendas**. É um dos domínios mais ricos no banco de dados AdventureWorks e nos permite criar métricas de negócio relevantes e poderosas.

### 🌟 Proposta de Modelo Dimensional (Esquema Estrela)

Um **esquema estrela** é a solução ideal (e a ensinada em sala de aula): um modelo simples e intuitivo, onde uma tabela central de fatos se conecta a várias tabelas de dimensão.

* **Tabela de Fatos (Fact Table):** Nossa tabela principal será a de **Vendas**. Ela vai armazenar as métricas (como valores e quantidades) e as chaves estrangeiras que a ligam às dimensões.

* **Tabelas de Dimensão (Dimension Tables):** As tabelas de dimensão dão contexto às métricas, respondendo a perguntas como "quem, o quê, onde, quando e como?". Para o nosso projeto de vendas, teremos as seguintes dimensões:

    * ⏰ **Tempo:** Para analisar vendas por dia, mês, ano, etc.
    * 🧑‍🤝‍🧑 **Cliente:** Para entender as vendas por cliente.
    * 📦 **Produto:** Para analisar o desempenho de cada produto.
    * 🗺️ **Localização da fatura (Geografia):** Para visualizar vendas por cidade, estado ou país.
    * 🗺️ **Localização da entrega (Geografia):** Para visualizar entregas de vendas por cidade, estado ou país.
    * 🤝 **Vendedor:** Para avaliar as vendas por cada membro da equipe.

---

### 📊 Proposta de 10 Indicadores (KPIs)

Com o modelo em mãos, podemos criar métricas poderosas para o nosso dashboard. Aqui estão 10 indicadores-chave (KPIs) que podemos extrair:

1.  **Receita Total:** A soma de todas as vendas realizadas.
2.  **Quantidade Total de Produtos Vendidos:** O volume total de itens comercializados.
3.  **Número Total de Transações de Venda:** A contagem de vendas únicas.
4.  **Ticket Médio por Venda:** A receita total dividida pelo número de transações.
5.  **Margem de Lucro Bruta:** A receita menos o custo dos produtos vendidos.
6.  **Vendas por Região:** Receita agregada por país, estado ou cidade.
7.  **Vendas por Categoria de Produto:** Receita por categoria de produto.
8.  **Crescimento de Vendas (Mês a Mês):** Comparação da receita do mês atual com o mês anterior.
9.  **Cliente com Maior Receita:** Identificação do cliente que mais gerou receita.
10. **Produto Mais Vendido:** Identificação do produto com a maior quantidade de vendas.