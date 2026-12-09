import json, csv, io
from bs4 import BeautifulSoup

#1. Structured metadata (csv)
meta_csv = 'product_id,category\nP101, Electronics\nP102, Books'
cat_map = {r['product_id']: r['category'] for r in csv.DictReader(io.StringIO(meta_csv))}

#2. semi structured metadata
api_json = '''[
    {"pid": "P101", "body":"<div>Battery <b>Ramro</b> cha! <br>/>Fast &amp; reliable. </div>"},
    {"pid": "P102", "body":"<div>Great<i>NLP</i> and <p>text book for PU!</p>. </div>"}]'''
    
#3. join metadata + extract clean unstructured corpus
corpus = [
    {
        "category" : cat_map[item['pid']],
        "text" : BeautifulSoup(item['body'], 'html.parser').get_text('', strip=True)
    }
    for item in json.loads(api_json)
]
print(corpus)