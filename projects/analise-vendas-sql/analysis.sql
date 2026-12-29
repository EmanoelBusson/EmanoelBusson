-- Cada linha de venda usa preço em centavos; pedidos cancelados não geram receita.
CREATE VIEW completed_items AS
SELECT o.order_id, o.order_date, o.region, o.channel,
       p.product_name, p.category, i.quantity,
       i.quantity * i.unit_price_cents AS revenue_cents
FROM orders o
JOIN items i ON i.order_id = o.order_id
JOIN products p ON p.product_id = i.product_id
WHERE o.status = 'Concluido';

-- Grão de pedido: impede que múltiplos itens inflem o denominador do ticket médio.
CREATE VIEW order_totals AS
SELECT order_id, order_date, region, channel, SUM(revenue_cents) AS revenue_cents
FROM completed_items
GROUP BY order_id, order_date, region, channel;

CREATE VIEW kpis AS
SELECT COUNT(*) AS completed_orders,
       SUM(revenue_cents)/100.0 AS revenue_brl,
       ROUND(AVG(revenue_cents)/100.0, 2) AS average_order_brl,
       (SELECT COUNT(*) FROM orders WHERE status='Cancelado') AS canceled_orders,
       ROUND(100.0 * (SELECT COUNT(*) FROM orders WHERE status='Cancelado') /
             NULLIF((SELECT COUNT(*) FROM orders),0),2) AS cancellation_pct
FROM order_totals;

CREATE VIEW monthly_sales AS
WITH monthly AS (
  SELECT SUBSTR(order_date,1,7) AS month, COUNT(*) AS orders,
         SUM(revenue_cents) AS revenue_cents
  FROM order_totals GROUP BY SUBSTR(order_date,1,7)
), previous AS (
  SELECT *, LAG(revenue_cents) OVER (ORDER BY month) AS prior_cents FROM monthly
)
SELECT month, orders, revenue_cents/100.0 AS revenue_brl,
       ROUND(100.0 * (revenue_cents-prior_cents)/NULLIF(prior_cents,0),2) AS change_pct
FROM previous;

CREATE VIEW category_sales AS
WITH grouped AS (
  SELECT category, SUM(quantity) AS units, SUM(revenue_cents) AS revenue_cents
  FROM completed_items GROUP BY category
)
SELECT category, units, revenue_cents/100.0 AS revenue_brl,
       DENSE_RANK() OVER (ORDER BY revenue_cents DESC) AS revenue_rank
FROM grouped;

CREATE VIEW channel_sales AS
SELECT channel, COUNT(*) AS orders, SUM(revenue_cents)/100.0 AS revenue_brl,
       ROUND(AVG(revenue_cents)/100.0,2) AS average_order_brl
FROM order_totals GROUP BY channel;

CREATE VIEW regional_sales AS
SELECT region, COUNT(*) AS orders, SUM(revenue_cents)/100.0 AS revenue_brl
FROM order_totals GROUP BY region;
