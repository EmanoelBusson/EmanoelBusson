# Casos de aceitação — Power BI logística

Valores de referência: [relatórios de dimensão](../reports/) gerados por Python e reconciliados por SQLite. Não representam execução no motor DAX.

| Contexto | Pedidos | Entregues | OTD | OTIF | Frete BRL |
|---|---:|---:|---:|---:|---:|
| Geral | 150 | 128 | 63,28% | 54,69% | 8.835,46 |
| Região Sul | 52 | 46 | 60,87% | 54,35% | 2.957,44 |
| Transportadora B | 47 | 44 | 59,09% | 50,00% | 3.074,44 |
| Março 2026 | 32 | 27 | 62,96% | 48,15% | 2.117,69 |

Sem entregas, OTD/OTIF devem ficar em branco (denominador zero). Pendentes e cancelados não integram o denominador. Total de 81 entregues no prazo e 70 completos no prazo. Compare os filtros individualmente e verifique tipos de data, centavos para reais, percentuais, consistência da seleção e legibilidade do layout antes de publicar um PBIX.
