# Power BI — painel comercial (guia de implementação)

Importe os três CSVs da pasta `data/` como orders, products e items. Defina IDs, quantity e unit_price_cents como inteiros; order_date como data. Crie relacionamentos 1:N de orders e products para items, com filtro unidirecional. Dados fictícios.

## Medidas propostas (validar no Power BI Desktop)

```dax
Receita = CALCULATE(SUMX(items, items[quantity] * items[unit_price_cents]) / 100, orders[status] = "Concluido")
Pedidos concluidos = CALCULATE(DISTINCTCOUNT(items[order_id]), orders[status] = "Concluido")
Ticket medio = DIVIDE([Receita], [Pedidos concluidos])
Taxa cancelamento = DIVIDE(CALCULATE(COUNTROWS(orders), orders[status] = "Cancelado"), COUNTROWS(orders))
```

Use cartões de receita, pedidos e ticket; gráfico mensal por order_date; barras por categoria e região; segmentadores de período e canal. A taxa de cancelamento tem granularidade de pedido e não deve ser interpretada por categoria sem modelagem adicional.

## Reconciliação sem filtros

Compare com reports/kpis.csv: R$ 4.948,00, 10 pedidos, ticket R$ 494,80 e 16,67% de cancelamento. Formate moeda e porcentagem. Teste filtros e documente capturas.

## Excel

Importe reports/monthly_sales.csv, category_sales.csv e kpis.csv via Power Query. Defina localidade adequada para decimais, crie gráficos e confira totais. Para tabelas dinâmicas por múltiplas dimensões, use as três tabelas de origem no modelo de dados.

Este guia não é um arquivo PBIX ou XLSX executado; as medidas propostas ainda precisam ser validadas no aplicativo.
