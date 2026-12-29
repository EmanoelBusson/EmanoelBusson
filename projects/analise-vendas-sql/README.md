# Análise comercial | SQLite + Python

Estudo prático guiado de análise de vendas, com **dados integralmente fictícios**, desenvolvido com assistência de IA para revisão e aprendizado. Não representa resultados de uma empresa real.

## Problema

Uma operação de varejo deseja avaliar faturamento bruto de pedidos concluídos, ticket médio, cancelamentos, evolução mensal e desempenho por categoria, canal e região.

## Modelo de dados

| Tabela | Granularidade | Chave |
|---|---|---|
| orders | Um pedido | order_id |
| products | Um produto | product_id |
| items | Um item de pedido | item_id |

São 12 pedidos, 22 itens, cinco produtos e três meses simulados. Os relacionamentos de pedidos e produtos com itens são 1:N. Os preços são inteiros em centavos; a apresentação em reais ocorre na consulta. Restrições de chave, status, quantidade e preço ajudam a evitar inconsistências.

## Resultados observados na base fictícia

| Indicador | Resultado |
|---|---:|
| Pedidos concluídos | 10 |
| Faturamento bruto* | R$ 4.948,00 |
| Ticket médio* | R$ 494,80 |
| Pedidos cancelados | 2 |
| Taxa de cancelamento | 16,67% |

*Excluindo pedidos cancelados. Sem impostos, devoluções, fretes ou descontos modelados.

- Fevereiro teve faturamento de R$ 1.939,00, crescimento de 37,03% sobre janeiro; março caiu 17,79% frente a fevereiro.
- Monitores lideraram o faturamento por categoria, com R$ 2.900,00.
- O canal online apresentou R$ 3.280,00, com ticket de R$ 656,00; loja, R$ 1.668,00, com ticket de R$ 333,60.
- A região Sul teve R$ 3.151,00 em faturamento bruto.

Esses resultados demonstram o método, não permitem inferir comportamento de mercado. Com somente 12 pedidos fictícios, as diferenças não sustentam decisões reais.

## Competências praticadas

SQL: JOIN, GROUP BY, agregações, CTEs, views, LAG, DENSE_RANK e NULLIF.
Python: ingestão de CSV, SQLite, exportação de relatórios e testes automatizados.

A view de totais por pedido evita inflar o ticket médio quando um pedido possui vários itens. Os testes reconciliam o faturamento de cada dimensão com o total.

## Reprodução

Requer apenas Python 3.10+ (biblioteca padrão).

```bash
git clone https://github.com/EmanoelBusson/EmanoelBusson.git
cd EmanoelBusson/projects/analise-vendas-sql
python run.py
python -m unittest discover -s tests -v
```

Os cinco relatórios em [reports/](reports/) estão versionados como exemplo e são regenerados pelo comando acima. Podem ser importados em Excel ou Power BI. O arquivo `analysis.sql` contém as consultas, e `schema.sql`, o modelo relacional.

## Evidências adicionais

- [Dashboard HTML](dashboard.html): baixe e abra no navegador; mudança da dimensão selecionada. `node test_dashboard.mjs` valida as quatro dimensões contra os CSVs em DOM simulado.
- [Workbook Excel](../analise-comercial-excel/): quatro abas, fórmulas e gráficos, KPIs reconciliados com SQL.
- [Power BI](powerbi/): consultas M, medidas DAX e tema preparados; validação no Desktop pendente.

## Próximo passo de aprendizado

- [ ] Recriar as consultas sem assistência e explicar a granularidade do ticket médio.
- [ ] Ampliar a base com mais períodos e cenários de qualidade.
- [ ] Importar as tabelas no Power BI e construir painel com medidas documentadas.
- [ ] Comparar a execução reproduzida com os relatórios versionados.
