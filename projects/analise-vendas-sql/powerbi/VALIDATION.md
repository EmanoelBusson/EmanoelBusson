# Casos de aceitação — Power BI comercial

Resultados de referência obtidos com SQLite/Python e relatórios versionados. Não representam execução em DAX.

| Segmentação | Receita BRL | Pedidos concluídos | Ticket médio BRL |
|---|---:|---:|---:|
| Nenhuma | 4.948,00 | 10 | 494,80 |
| Região: Sul | 3.151,00 | 3 | 1.050,33 |
| Região: Sudeste | 1.288,00 | 4 | 322,00 |
| Região: Nordeste | 509,00 | 3 | 169,67 |
| Canal: Online | 3.280,00 | 5 | 656,00 |
| Canal: Loja | 1.668,00 | 5 | 333,60 |

Sem filtros: 2 cancelados de 12 pedidos (16,67%). Sob filtro de status Cancelado, receita e ticket não devem apresentar receita válida. Não usar categoria de produto como filtro de cartões de pedido. Compare a soma das categorias e dos meses com R$ 4.948,00. No Desktop, confira formato BRL e porcentagens, relacionamentos 1:N, integridade dos IDs e interações dos segmentadores. Salve PBIX só após esses testes.
