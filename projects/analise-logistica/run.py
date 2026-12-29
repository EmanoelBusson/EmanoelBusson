"""Generate a deterministic synthetic logistics case, validate and report."""
import csv
import json
from datetime import date, timedelta
from pathlib import Path
import random
import sqlite3

ROOT = Path(__file__).resolve().parent
FIELDS = 'order_id order_date promised_date delivered_date region carrier status ordered_qty delivered_qty freight_cents'.split()

def generate():
    rng = random.Random(42)
    rows = []
    for i in range(150):
        ordered = date(2026, 1, 1) + timedelta(days=i % 90)
        promised = ordered + timedelta(days=rng.randint(2, 7))
        region = rng.choice(['Sudeste', 'Sul', 'Nordeste'])
        carrier = rng.choice(['Transportadora A', 'Transportadora B', 'Transportadora C'])
        status = rng.choices(['Entregue', 'Pendente', 'Cancelado'], [83, 11, 6])[0]
        qty = rng.randint(1, 20)
        done = promised + timedelta(days=rng.choices([-2, -1, 0, 1, 2, 4], [10, 25, 35, 15, 10, 5])[0])
        delivered = done.isoformat() if status == 'Entregue' else ''
        actual = qty if rng.random() < .85 else rng.randint(0, qty-1)
        rows.append(dict(zip(FIELDS, [f'PED-{i+1:04}', ordered.isoformat(), promised.isoformat(), delivered,
                     region, carrier, status, qty, actual if delivered else 0,
                     rng.randint(1600, 12000) if delivered else 0])))
    return rows

def validate(rows):
    ids = set()
    for r in rows:
        if r['order_id'] in ids or not r['order_id']:
            raise ValueError('ID inválido ou duplicado')
        ids.add(r['order_id'])
        ordered, promised = map(date.fromisoformat, (r['order_date'], r['promised_date']))
        if promised < ordered or r['status'] not in ('Entregue','Pendente','Cancelado'):
            raise ValueError('Prazo/status inválido')
        if r['ordered_qty'] <= 0 or not 0 <= r['delivered_qty'] <= r['ordered_qty'] or r['freight_cents'] < 0:
            raise ValueError('Quantidade/frete inválido')
        if r['status'] == 'Entregue':
            if date.fromisoformat(r['delivered_date']) < ordered:
                raise ValueError('Entrega anterior ao pedido')
        elif r['delivered_date'] or r['delivered_qty'] or r['freight_cents']:
            raise ValueError('Pedido não entregue com registro de entrega')

def metrics(rows):
    delivered = [r for r in rows if r['status'] == 'Entregue']
    ontime = [r for r in delivered if r['delivered_date'] <= r['promised_date']]
    full = sum(r['delivered_qty'] == r['ordered_qty'] for r in ontime)
    n = len(delivered)
    return dict(orders=len(rows), delivered=n, pending=sum(r['status']=='Pendente' for r in rows),
                canceled=sum(r['status']=='Cancelado' for r in rows), on_time=len(ontime),
                late=n-len(ontime), otif_count=full, freight_cents=sum(r['freight_cents'] for r in delivered),
                otd_pct=round(100*len(ontime)/n,2) if n else None,
                otif_pct=round(100*full/n,2) if n else None,
                avg_freight=round(sum(r['freight_cents'] for r in delivered)/100/n,2) if n else None)

def sql_metrics(rows):
    with sqlite3.connect(':memory:') as db:
        db.executescript((ROOT/'schema.sql').read_text())
        db.executemany('INSERT INTO shipments VALUES ('+','.join('?' for _ in FIELDS)+')',
                       [[r[f] for f in FIELDS] for r in rows])
        db.row_factory = sqlite3.Row
        return dict(db.execute('SELECT * FROM kpis').fetchone())

def write_csv(path, rows, fields):
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def main():
    rows = generate()
    validate(rows)
    k = metrics(rows)
    assert k == sql_metrics(rows), (k, sql_metrics(rows))
    write_csv(ROOT/'data/shipments.csv', rows, FIELDS)
    write_csv(ROOT/'reports/kpis.csv', [k], list(k))
    for dim in ['region','carrier','month']:
        key = (lambda r:r['order_date'][:7]) if dim=='month' else (lambda r:r[dim])
        groups = [{dim:g, **metrics([r for r in rows if key(r)==g])} for g in sorted({key(r) for r in rows})]
        write_csv(ROOT/f'reports/by_{dim}.csv', groups, [dim,*k])
    html=(ROOT/'dashboard.template.html').read_text().replace('__DATA__',json.dumps(rows,ensure_ascii=False))
    (ROOT/'dashboard.html').write_text(html)
    print(json.dumps(k,ensure_ascii=False))

if __name__ == '__main__':
    main()
