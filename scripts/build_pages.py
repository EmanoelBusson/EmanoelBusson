"""Build a static, whitelisted portfolio site (no repo metadata or private files)."""
import csv
import hashlib
import io
import json
from datetime import date, datetime, timezone
from pathlib import Path
import shutil
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"pages-site"
SOURCE="https://raw.githubusercontent.com/wcota/covid19br/master/cases-brazil-states.csv"
UFS=set("AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO".split())

def build(source):
    records={}
    for row in csv.DictReader(io.StringIO(source.decode("utf-8-sig"))):
        uf=row["state"].strip().upper()
        if uf not in UFS: continue
        try: d=date.fromisoformat(row["date"])
        except ValueError: continue
        def num(key):
            try:
                n=float(row[key])
                return n if n==n and abs(n)!=float("inf") else None
            except (ValueError,TypeError): return None
        values=(num("newCases"),num("newDeaths"))
        key=(uf,d)
        if key in records and records[key]!=values:
            raise ValueError("Conflicting source observations for "+str(key))
        records[key]=values
    if not records: raise ValueError("No valid COVID records")
    groups={}
    for (uf,d),values in records.items():
        key=(uf,d.strftime("%Y-%m"))
        item=groups.setdefault(key,[0,0,0,0])
        for i,v in enumerate(values):
            if v is not None:
                item[i]+=v; item[i+2]+=1
    rows=[{"uf":uf,"month":month,"cases":v[0] if v[2] else None,"deaths":v[1] if v[3] else None,"cases_days":v[2],"deaths_days":v[3]} for (uf,month),v in sorted(groups.items())]
    return {"rows":rows,"source_sha256":hashlib.sha256(source).hexdigest(),"extracted_utc":datetime.now(timezone.utc).isoformat(),"records":len(records),"ufs":len({uf for uf,d in records}),"first":min(d for uf,d in records).isoformat(),"last":max(d for uf,d in records).isoformat()}

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    files=["demo/index.html","projects/analise-vendas-sql/dashboard.html","projects/analise-logistica/dashboard.html","projects/analise-comercial-excel/Analise_Comercial_Excel.xlsx","projects/analise-comercial-excel/Painel.png"]
    for file in files:
        target=OUT/file
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(ROOT/file,target)
    home=(OUT/"demo/index.html").read_text()
    home=home.replace('<h2>Power BI</h2>','<h2>COVID-19 no Brasil</h2><p>Séries históricas mensais de casos e óbitos notificados por UF. Demonstração estática da base pública.</p><a class="primary" href="../covid/index.html">Abrir painel COVID-19</a></article><article><h2>Power BI</h2>')
    (OUT/"demo/index.html").write_text(home)
    (OUT/"index.html").write_text(home.replace('../projects/','projects/').replace('../covid/','covid/'))
    with urlopen(SOURCE,timeout=60) as response: snapshot=response.read()
    data=build(snapshot)
    (OUT/"covid").mkdir()
    template=(ROOT/"demo/covid.template.html").read_text()
    (OUT/"covid/index.html").write_text(template.replace("__COVID_DATA__",json.dumps(data,ensure_ascii=False)))
    (OUT/".nojekyll").touch()
    print(json.dumps({k:v for k,v in data.items() if k!="rows"},ensure_ascii=False))
    print("Pages site ready:",len(list(OUT.rglob("*"))),"entries")

if __name__=="__main__":
    main()
