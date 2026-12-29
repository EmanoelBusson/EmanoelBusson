-- Execute schema.sql, then import data/shipments.csv, before querying.
SELECT * FROM kpis;
SELECT region, COUNT(*) AS orders, SUM(delivered) AS delivered,
 ROUND(100.0*SUM(on_time)/NULLIF(SUM(delivered),0),2) AS otd_pct,
 ROUND(100.0*SUM(otif)/NULLIF(SUM(delivered),0),2) AS otif_pct
FROM flags GROUP BY region ORDER BY otif_pct;
SELECT carrier, SUM(delivered)-SUM(on_time) AS late,
 ROUND(100.0*SUM(otif)/NULLIF(SUM(delivered),0),2) AS otif_pct
FROM flags GROUP BY carrier ORDER BY late DESC;
SELECT SUBSTR(order_date,1,7) AS month, SUM(freight_cents)/100.0 AS freight_brl
FROM flags GROUP BY month ORDER BY month;
