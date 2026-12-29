CREATE TABLE shipments (
 order_id TEXT PRIMARY KEY, order_date TEXT NOT NULL, promised_date TEXT NOT NULL,
 delivered_date TEXT NOT NULL, region TEXT NOT NULL, carrier TEXT NOT NULL,
 status TEXT NOT NULL CHECK(status IN ('Entregue','Pendente','Cancelado')),
 ordered_qty INTEGER NOT NULL CHECK(ordered_qty > 0), delivered_qty INTEGER NOT NULL CHECK(delivered_qty BETWEEN 0 AND ordered_qty),
 freight_cents INTEGER NOT NULL CHECK(freight_cents >= 0)
);
CREATE VIEW flags AS
SELECT *, status='Entregue' AS delivered,
 status='Entregue' AND delivered_date<=promised_date AS on_time,
 status='Entregue' AND delivered_date<=promised_date AND delivered_qty=ordered_qty AS otif
FROM shipments;
CREATE VIEW kpis AS
SELECT COUNT(*) AS orders, COALESCE(SUM(delivered),0) AS delivered,
 COALESCE(SUM(status='Pendente'),0) AS pending, COALESCE(SUM(status='Cancelado'),0) AS canceled,
 COALESCE(SUM(on_time),0) AS on_time, COALESCE(SUM(delivered)-SUM(on_time),0) AS late,
 COALESCE(SUM(otif),0) AS otif_count, COALESCE(SUM(freight_cents),0) AS freight_cents,
 ROUND(100.0*SUM(on_time)/NULLIF(SUM(delivered),0),2) AS otd_pct,
 ROUND(100.0*SUM(otif)/NULLIF(SUM(delivered),0),2) AS otif_pct,
 ROUND(SUM(freight_cents)/100.0/NULLIF(SUM(delivered),0),2) AS avg_freight
FROM flags;
