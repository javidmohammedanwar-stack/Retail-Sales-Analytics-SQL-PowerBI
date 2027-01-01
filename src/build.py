"""Rebuild a wholly synthetic retail fact table and verified SQL outputs. Python stdlib only."""
from pathlib import Path
import csv, json, random, sqlite3, datetime as dt
ROOT=Path(__file__).resolve().parents[1]
PRODUCTS=[
('P01','Wireless mouse','Electronics',89900,52000),('P02','USB-C hub','Electronics',159900,105000),
('P03','Desk lamp','Home & Office',129900,72000),('P04','Laptop stand','Home & Office',99900,54000),
('P05','Notebook set','Stationery',34900,15000),('P06','Pen set','Stationery',24900,11000),
('P07','Headphones','Electronics',199900,141000),('P08','Storage organizer','Home & Office',64900,32000),
('P09','Planner','Stationery',44900,19000)]
REGIONS=['North','South','East','West']
CHANNELS=['Online','Store']
def generate(seed=20270101,orders=2400):
    r=random.Random(seed)
    start=dt.date(2025,1,1); stop=dt.date(2026,12,31)
    dates=[((start+dt.timedelta(days=i)).isoformat(),(start+dt.timedelta(days=i)).year,(start+dt.timedelta(days=i)).month,(start+dt.timedelta(days=i)).strftime('%Y-%m')) for i in range((stop-start).days+1)]
    markets=[(f'M{i+1:02d}',reg,ch) for i,(reg,ch) in enumerate((reg,ch) for reg in REGIONS for ch in CHANNELS)]
    weights=[(1.25 if d[1]==2026 else 1)*(1.6 if d[2] in (10,11,12) else 1) for d in dates]
    facts=[]
    for n in range(1,orders+1):
        date=r.choices(dates,weights=weights)[0][0]
        market=r.choices(markets,weights=[1,1,2,1.4,.9,.7,1.2,1.1])[0][0]
        for j,p in enumerate(r.sample(PRODUCTS,r.choices([1,2,3],[.6,.3,.1])[0]),1):
            units=r.choices([1,2,3,4],[.58,.27,.11,.04])[0]
            gross=p[3]*units
            discount=gross*r.choice([0,500,1000,1500,2000])//10000
            facts.append((f'L{n:05d}-{j}',f'O{n:05d}',date,p[0],market,units,gross,discount,gross-discount,p[4]*units))
    return {'dim_date':dates,'dim_product':PRODUCTS,'dim_market':markets,'fact_sales':facts}
def load(db, tables):
    db.executescript((ROOT/'sql/schema.sql').read_text())
    for table,rows in tables.items():
        db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in rows[0])})",rows)
    db.commit()
def analyse(db):
    sql=(ROOT/'sql/analysis.sql').read_text()
    output={}
    for block in sql.split('-- name: ')[1:]:
        name,query=block.split('\n',1)
        cur=db.execute(query)
        names=[x[0] for x in cur.description]
        output[name]={ 'columns':names,'rows':[dict(zip(names,row)) for row in cur.fetchall()]}
    return output
def build():
    tables=generate()
    with sqlite3.connect(':memory:') as db:
        load(db,tables)
        for table in tables:
            cur=db.execute('SELECT * FROM '+table)
            with (ROOT/'data'/f'{table}.csv').open('w',newline='',encoding='utf-8') as f:
                w=csv.writer(f);w.writerow([i[0] for i in cur.description]);w.writerows(cur)
        results=analyse(db)
        for name,report in results.items():
            with (ROOT/'results'/f'{name}.csv').open('w',newline='',encoding='utf-8') as f:
                w=csv.DictWriter(f,report['columns']);w.writeheader();w.writerows(report['rows'])
        (ROOT/'results/metrics.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results['overview']['rows'][0],indent=2))
if __name__=='__main__':build()
