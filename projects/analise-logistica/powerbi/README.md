# Power BI — modelo de logística preparado para montagem

Não é um arquivo PBIX/PBIP pronto: Power BI Desktop não está disponível no ambiente Linux usado para elaborar o projeto. Os scripts M e DAX estão preparados, mas **não foram executados no motor do Power BI**. Os resultados esperados foram validados independentemente em Python e SQLite.

1. No Power BI Desktop, crie um parâmetro de texto `BasePath` com o caminho absoluto da pasta deste projeto (sem barra final).
2. Crie uma consulta em branco chamada `Shipments`; cole [Shipments.m](Shipments.m) no Editor Avançado. Feche e aplique.
3. Modelo: uma tabela no grão de pedido, chave `order_id`. Use região, transportadora e data do pedido como dimensões de filtragem nesta pequena base. Não há necessidade de JOIN.
4. Crie as medidas de [measures.dax](measures.dax) individualmente. Formate OTD/OTIF como porcentagem (2 casas), frete como BRL. Importe [theme.json](theme.json) em Exibir > Temas.
5. Interface: cartões de pedidos, entregues, pendentes, cancelados, atrasos, OTD e OTIF; barras por transportadora e tabela por região; segmentações de região, transportadora e mês de pedido.
6. Valide contra [kpis.csv](../reports/kpis.csv) e os relatórios por dimensão. Sem filtros: 150 pedidos, 128 entregues, 81 no prazo, 70 completos no prazo, OTD 63,28%, OTIF 54,69%, frete R$ 8.835,46. Para Sul: 52 pedidos, 46 entregues, OTD 60,87%, OTIF 54,35%. Sem entregas, OTD/OTIF devem ficar em branco.
7. Salve o PBIX localmente e publique somente depois de verificar os números e o layout. Nenhuma conta comercial ou serviço Power BI é necessário para a montagem local.

[Casos de aceitação com resultados de referência](VALIDATION.md).
