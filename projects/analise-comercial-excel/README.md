# Excel — painel comercial

Workbook Excel com dados fictícios do [projeto SQL](../analise-vendas-sql/), 12 pedidos, 22 itens e cinco produtos.

**[Baixar Analise_Comercial_Excel.xlsx](Analise_Comercial_Excel.xlsx)**

![Painel comercial](Painel.png)

## Como usar

Abra no Excel (ou aplicativo compatível). Quatro abas: Painel, Pedidos, Itens e Produtos. As células amarelas são entradas; as demais contêm fórmulas ou resultados. Altere a quantidade de um item concluído para observar o recálculo dos indicadores. As fórmulas usam intervalos fixos desta amostra; para novas linhas, amplie os intervalos/formulas dos relatórios e gráficos.

- `VLOOKUP` para associar produto e status; `SUMIF/SUMIFS` para os totais; `COUNTIFS` e `IFERROR` para os indicadores. Dois gráficos nativos vinculados às células.
- Receita considera apenas pedidos concluídos: R$ 4.948,00; 10 pedidos; ticket R$ 494,80; 2 cancelados; 16,67% de cancelamento.
- Validação por reconciliação mensal e categoria (diferença zero), comparação SQL e teste de alteração de quantidade: receita passou para R$ 5.068,00 e retornou ao valor original após restauração.
- Verificações de fórmula e formatação do XLSX aprovadas. Prévia renderizada; arquivo não aberto no Microsoft Excel Desktop nesta execução.
- Não usa tabela dinâmica nativa; as agregações são fórmulas recalculáveis. Dados simulados, sem informações pessoais. Projeto didático com assistência de IA.
