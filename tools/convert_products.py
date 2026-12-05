"""Convert user-supplied CSV; never evaluate its Python-like strings."""
import csv, re, html, json, sys, hashlib
from pathlib import Path
from collections import Counter
MARK=re.compile(r"\{\s*'lang'\s*:\s*'?([a-zA-Z_-]+)'?\s*,\s*'text'\s*:\s*")
def clean(s):
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]*>','',s))).strip()
def pick(s):
    if not s or s.strip()=='[]': return '', 'missing'
    ms=list(MARK.finditer(s)); found=[]
    if not ms: return '', 'unparsed'
    for i,m in enumerate(ms):
        end=ms[i+1].start() if i+1<len(ms) else len(s)
        v=re.sub(r"\}\s*(?:,\s*|\]\s*)$",'',s[m.end():end].strip()).strip()
        if len(v)>=2 and v[0]==v[-1] and v[0] in "\"'": v=v[1:-1]
        v=clean(v.replace('\\n',' ').replace('\\r',' '))
        if v: found.append((m[1],v))
    for lang in ('id','main','en'):
        for l,v in found:
            if l==lang:return v,l
    return (found[0][1],found[0][0]) if found else ('','unparsed')
def convert(src,out):
    out.mkdir(parents=True,exist_ok=True);rows=[];seen=set();counts=Counter()
    with src.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        for r in reader:
            code=r['barcode'];assert code not in seen;seen.add(code)
            name,nlang=pick(r['product_name']); ing,ilang=pick(r['ingredients_text'])
            counts['name_available']+=bool(name);counts['ingredients_available']+=bool(ing)
            counts['name_unparsed']+=nlang=='unparsed';counts['ingredients_unparsed']+=ilang=='unparsed'
            rows.append(dict(barcode=code,name=name,brand=clean(r['brands']),category=clean(r['categories']),ingredients=ing,language=ilang,natrium_mg=None))
    files=[]
    for i in range(0,len(rows),1000):
        p=out/f'products-{i//1000+1:02}.json';p.write_text(json.dumps(rows[i:i+1000],ensure_ascii=False,separators=(',',':')),encoding='utf-8');assert p.stat().st_size<1000000
        files.append({'path':'./assets/products/'+p.name,'count':len(rows[i:i+1000]),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    manifest={'count':len(rows),'source':'produk_indonesia.csv (unggahan pengguna; asal upstream dan lisensi belum dikonfirmasi)','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'counts':dict(counts),'files':files}
    (out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2));print(json.dumps(manifest,ensure_ascii=False,indent=2))
if __name__=='__main__':convert(Path(sys.argv[1]),Path(sys.argv[2]))
