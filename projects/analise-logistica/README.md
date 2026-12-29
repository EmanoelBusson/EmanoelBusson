# Análise logística | OTD e OTIF

Estudo de portfólio para Analista de Dados Júnior: investigar atrasos, nível de serviço e custo de frete de uma operação simulada, com Python, SQL, CSV e painel interativo. Desenvolvido como projeto de estudo com assistência de IA; não representa experiência em uma empresa.

## Perguntas de negócio

- Qual a proporção de entregas no prazo e completas?
- Quais transportadoras apresentam menor OTIF?
- Como prazo e frete variam entre regiões e meses do pedido?

## Resultado (base simulada)

| Indicador | Resultado |
|---|---:|
| Pedidos | 150 |
| Entregues | 128 |
| Pendentes / cancelados | 17 / 5 |
| Entregues com atraso | 47 |
| OTD (no prazo / entregues) | 63,28% |
| OTIF (no prazo e completos / entregues) | 54,69% |
| Frete total / médio por entrega | R$ 8.835,46 / R$ 69,03 |

A transportadora B tem OTIF de 50,00%, contra 61,11% da A. Março apresenta OTIF de 48,15% e frete médio de R$ 78,43. Prioridade de investigação hipotética: causas de atraso e pedidos incompletos por transportadora, região e mês. Não há evidência causal nem meta contratual nesta amostra.

## Executar

Com Python 3 (biblioteca padrão, sem instalação de dependências):

```bash
python run.py
python -m unittest discover -s tests -v
```

Abra [dashboard.html](dashboard.html) no navegador após baixar o arquivo. Os filtros de região, transportadora e mês recalculam indicadores e gráficos a partir dos 150 registros. O HTML funciona offline; a visualização de código no GitHub não executa JavaScript.


- [Dados sintéticos](data/shipments.csv) e [relatórios CSV](reports/).
- [SQL](schema.sql) e [consultas](analysis.sql): modelo SQLite, indicadores e agregações. O script compara os KPIs SQL com Python.
- [Power BI](powerbi/): scripts M, medidas DAX, tema e roteiro de montagem/validação (PBIX ainda pendente).

## Dicionário e metodologia

Cada linha é um pedido fictício, gerado com semente 42, sem dados pessoais ou fonte empresarial. `order_id`: chave única; `order_date`, `promised_date`, `delivered_date`: datas ISO (entrega vazia quando não entregue); `region`, `carrier`: dimensões; `status`: Entregue/Pendente/Cancelado; `ordered_qty`, `delivered_qty`: unidades; `freight_cents`: centavos de real, registrados somente para entregas.

A validação verifica duplicatas, datas, status, quantidades e frete; seis testes verificam consistência, paridade SQL/Python, erros e denominadores vazios. OTD e OTIF usam somente entregas; quando não há entregas, retornam ausência de valor. O mês refere-se ao pedido, não à entrega. A simulação não modela entregas parciais em trânsito, distância, custo de cancelamento nem SLA real. Os achados demonstram técnica, não desempenho comercial real.

Teste adicional: `node tests/test_dashboard.mjs` verifica os filtros, indicadores e estado vazio em runtime JavaScript com DOM simulado (Node.js). A apresentação visual em navegador real ainda precisa ser revisada.
