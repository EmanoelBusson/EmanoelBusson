# Demonstrações do portfólio

**Casos de estudo com dados simulados, não métricas empresariais reais.**

- [Painel comercial HTML](../projects/analise-vendas-sql/dashboard.html)
- [Painel logístico HTML](../projects/analise-logistica/dashboard.html)
- [Planilha Excel](../projects/analise-comercial-excel/Analise_Comercial_Excel.xlsx) e [prévia](../projects/analise-comercial-excel/Painel.png)
- [Materiais Power BI comercial](../projects/analise-vendas-sql/powerbi/) e [logística](../projects/analise-logistica/powerbi/)

## Abrir as demonstrações
1. Baixe o ZIP do repositório (Code > Download ZIP) e extraia.
2. Abra `demo/index.html` no navegador para navegar entre as demonstrações locais.
3. Alternativamente, acesse [GitHub Actions](https://github.com/EmanoelBusson/EmanoelBusson/actions/workflows/data-quality.yml) e baixe o artefato `portfolio-demo-and-browser-evidence` da execução bem-sucedida mais recente, se disponível. Extraia e abra `demo-package/demo/index.html`. Artefatos requerem sessão GitHub e têm retenção limitada.

O GitHub exibe o código HTML, não executa os painéis no visualizador de arquivos. A página acima é um índice estático local; não é uma publicação GitHub Pages. As medidas Power BI precisam ser abertas e validadas no Desktop.

## Versão para GitHub Pages

O [workflow Portfolio Pages](https://github.com/EmanoelBusson/EmanoelBusson/actions/workflows/pages.yml) gera um site estático restrito aos arquivos públicos de demonstração, incluindo uma versão mensal do estudo COVID-19 (dados públicos atribuídos à fonte). A opção manual `deploy` publica o site quando o Source do GitHub Pages estiver configurado como GitHub Actions. O workflow de build também oferece o artefato `portfolio-pages-site` sem configurar hospedagem. O app Streamlit original permanece disponível no próprio repositório.
