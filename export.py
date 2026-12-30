"""Recreate the CSV snapshot from the static website. Python 3.10+, no network."""
import csv, gzip, json, io, re, hashlib
from collections import Counter
from contextlib import ExitStack
from pathlib import Path

root = Path(__file__).resolve().parent
page = (root / 'index.html').read_text(encoding='utf-8')
db = json.loads(page.split('id="records">')[1].split('</script>')[0])
catalog = page.split('const catalog=`')[1].split('`')[0].strip().splitlines()
out = root / 'csv'
out.mkdir(exist_ok=True)
ids = db['publicationIds']
assert len(catalog) == 2 * len(ids) == 2 * len(set(ids))
monthly_bundles = set()
with (out / 'publications.csv').open('w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['publication_id','title','other_names','location','region','language','section','frequency','first_year','last_year','records'])
    for i, pid in enumerate(ids):
        region, city, lang = catalog[i*2].split('|')
        title, *names = catalog[i*2+1].split(' ',1)[1].split(';')
        if title in ('Eichsfeldia','Eichsfelder Volks-Blätter','Der 7. Tag'):
            monthly_bundles.add(i)
        section = 3 if i >= db['worldStart'] and i != db['lion'] else 2 if lang in ('Chinese','Japanese','Korean') else 1
        freq, _, first, last, _ = db['stats'][i]
        freq = {'Bimonthly': 'Every two months', 'Semimonthly': 'Twice monthly'}.get(freq, freq)
        w.writerow([pid,title,'; '.join(names),city,region,lang,section,freq,first,last,sum(db['coverage'][i].values())])

def link(key):
    if key.startswith('the-tatler/1938/') and key.endswith('.rar/'):
        return 'https://archive.org/download/'+key
    if re.fullmatch(r'[a-zA-Z0-9_-]+@n\d+',key):
        key = key.replace('@','/page/')+'/mode/1up'
    return 'https://archive.org/details/'+key

def decode(token, date, codes):
    if ':' in token:
        i, key = token.split(':',1)
        return int(i), key
    code, _, suffix = token.partition('~')
    i, pattern, sep = codes[code]
    stamp = date[8:]+date[5:7]+date[:4] if sep == 'dmy' else date.replace('-',sep)
    return i, pattern.replace('@',stamp,1)+suffix

counts = [Counter() for _ in ids]
writers = {}
translations = {}
def emit(i, date, key, kind='issue', end='', note=''):
    year = int(date[:4])
    counts[i][str(year)] += 1
    note = db.get('reportLabels',{}).get(key,note)
    alt = db['alternates'].get(key,[])
    if note.startswith('alt='):
        alt, note = [note[4:]], ''
    if key in db['halfLabels']:
        note = 'Estimated half '+str(db['halfLabels'][key])
        date = date[:7]
    if key in db['combinedEnd']:
        last = db['combinedEnd'][key]
        end = f"{int(year)+(last<int(date[5:7]))}-{last:02}"
    translated_date, translation = translations.get(key, ('',''))
    if key.startswith('txlink-'):
        assert translation
        date, key = translated_date, ''
    primary = link(key) if key else translation
    if primary.startswith('https://yeoksayeou.github.io/'):
        primary = primary.replace('?lang=en&issue=', '?issue=')
    writers[year-year%5].writerow([ids[i],date,end,kind,key,primary,' '.join(map(link,alt)),note,translation])

with ExitStack() as stack:
    for start, name in db['chunks'].items():
        stream = stack.enter_context(gzip.GzipFile(out/(name.split('.')[0]+'.csv.gz'),'wb',mtime=0))
        writer = csv.writer(stack.enter_context(io.TextIOWrapper(stream,encoding='utf-8-sig',newline='')))
        writers[int(start)] = writer
        writer.writerow(['publication_id','date','end_month','type','archive_key','url','alternate_urls','note','translation_url'])
        data = (root/'data'/name).read_bytes()
        assert hashlib.sha256(data).hexdigest()[:12] == name.split('.')[1]
        block = json.loads(data.decode().strip().removeprefix('registerChunk('+start+',').removesuffix(')'))
        translations.update(block['translations'])
        for field in ('days','worldDays'):
            for date, tokens in block[field].items():
                if date[:4] < start: continue
                for token in tokens.split():
                    i, key = decode(token,date,block['codes'])
                    emit(i,date,key)
        for month, rows in block['months'].items():
            for i,key,issued in rows:
                if issued.startswith(month):
                    emit(i,month,key,'bundle' if i in monthly_bundles else 'issue',note=db['bundledTitles'].get(key,''))
        for year,rows in block['years'].items():
            for i,key in rows:
                emit(i,year,key,note=block['numberedLabels'].get(key,''))
    for i,rows in db['volumes'].items():
        for first,last,key,note in rows:
            emit(int(i),first,key,'bundle',last,note)
assert counts == db['coverage']
assert sum(sum(c.values()) for c in counts) == db['count']
print(len(ids),db['count'])

with (out / 'undated.csv').open('w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['publication_id', 'issue_label', 'archive_key', 'url'])
    for pid, links in db.get('undatedIssues', {}).items():
        for label, key in links:
            w.writerow([pid, label, key, 'https://archive.org/details/' + key])
