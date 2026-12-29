"""Executa o estudo SQL localmente e exporta relatórios CSV compatíveis com BI."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VIEWS = {
    "kpis": "1",
    "monthly_sales": "month",
    "category_sales": "revenue_rank, category",
    "channel_sales": "revenue_brl DESC, channel",
    "regional_sales": "revenue_brl DESC, region",
}
TABLES = {
    "orders": ("order_id", "order_date", "region", "channel", "status"),
    "products": ("product_id", "product_name", "category"),
    "items": ("item_id", "order_id", "product_id", "quantity", "unit_price_cents"),
}

def build_db():
    db = sqlite3.connect(":memory:")
    db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
    for table, fields in TABLES.items():
        with (ROOT / "data" / f"{table}.csv").open(encoding="utf-8", newline="") as file:
            rows = csv.DictReader(file)
            if tuple(rows.fieldnames or []) != fields:
                raise ValueError(f"Colunas inválidas: {table}")
            db.executemany(
                f"INSERT INTO {table} ({','.join(fields)}) VALUES ({','.join('?' for _ in fields)})",
                ([row[field] for field in fields] for row in rows),
            )
    # Todos os pedidos devem ter itens, inclusive os cancelados.
    missing = db.execute("SELECT count(*) FROM orders WHERE NOT EXISTS (SELECT 1 FROM items WHERE items.order_id=orders.order_id)").fetchone()[0]
    if missing:
        raise ValueError("Há pedidos sem itens")
    db.executescript((ROOT / "analysis.sql").read_text(encoding="utf-8"))
    return db

def export(db, directory):
    directory.mkdir(parents=True, exist_ok=True)
    for view, ordering in VIEWS.items():
        result = db.execute(f"SELECT * FROM {view} ORDER BY {ordering}")
        with (directory / f"{view}.csv").open("w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([col[0] for col in result.description])
            writer.writerows(result)

if __name__ == "__main__":
    with build_db() as database:
        export(database, ROOT / "reports")
        print("Relatórios gerados em reports/")
        print(database.execute("SELECT * FROM kpis").fetchone())
