# Power BI — scripts para montagem do painel comercial

Crie o parâmetro de texto `BasePath` (pasta raiz deste estudo SQL), três consultas em branco chamadas `Orders`, `Items` e `Products`, e cole os respectivos arquivos M. Relacione:

- Orders[order_id] (1) → Items[order_id] (*)
- Products[product_id] (1) → Items[product_id] (*)

Direção única das dimensões/pedidos para itens. Crie as medidas de [measures.dax](measures.dax), uma de cada vez. Use cartões de receita, pedidos concluídos, cancelamentos, taxa e ticket no nível de pedido, barras de receita por mês do pedido e por categoria, segmentações de região e canal. Não filtre cartões de pedido por categoria de produto: a granularidade é diferente e a relação unidirecional não propaga esse filtro para Orders. Desative a interação de visual de categoria sobre cartões de pedido. Importe [theme.json](theme.json).

Compare os números de [relatórios CSV](../reports/) com os cartões: R$ 4.948,00; 10 concluídos; 2 cancelados; 16,67%; R$ 494,80. Validação independente em SQLite, não no Power BI Desktop.

**Limite:** scripts M e DAX preparados, porém não executados no motor Power BI; não é um PBIX/PBIP e não há publicação no serviço.

[Casos de aceitação com resultados de referência](VALIDATION.md).
