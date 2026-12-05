"""Isolated DOM integration fixture; no network, no actual browser storage or service worker tests.
Loads actual HTML, CSS and ES modules from candidate; relative imports rewritten to data URLs
only inside test. Fetch is replaced with local immutable dataset files. Not deployment evidence.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,base64,sys,json
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve(); modules={}
def mod(name):
 if name not in modules:
  s=(root/name).read_text();s=re.sub(r"(from\s*['\"])(\./[^'\"]+)(['\"])",lambda m:m[1]+mod(m[2][2:])+m[3],s)
  modules[name]='data:text/javascript;base64,'+base64.b64encode(s.encode()).decode()
 return modules[name]
html=(root/'index.html').read_text();html=re.sub(r'<script\s+type="module"[^>]*>\s*</script>','',html);html=re.sub(r'<link\b[^>]*>','',html)
html=html.replace("<head>",'<head><base href="https://saring-fixture.invalid/">',1)
assets={ './'+str(x.relative_to(root)):json.loads(x.read_text()) for x in (root/'assets').rglob('*.json')}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort()));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{transaction(){return {objectStore(){return {get(){const q={result:undefined};setTimeout(()=>q.onsuccess(),0);return q}}}}}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000)


 page.set_viewport_size({'width':1440,'height':900})
 page.wait_for_function("Array.from(document.querySelectorAll('[data-photo]')).every(x=>x.naturalWidth>0)")
 assert page.locator('img[data-photo="./assets/photos/catatan-makan.webp"]').count()==1
 assert page.locator('.photo-tile').last.locator('.photo-credit').text_content().find('Foto unggahan pengguna')>=0
 print('B18-01 local replacement photo PASS',flush=True)
 page.evaluate('location.hash="database"');page.wait_for_selector('#dayfoodq');page.fill('#dayfoodq','segau');assert page.locator('#dayfoodResults summary').count()>=2
 page.select_option('#dbsource','Pangan lokal Dayak');page.fill('#search','kalakai');assert page.locator('#records').inner_text().count('perlu telaah')>=2
 print('B18-02 local catalogue and general filter PASS',flush=True)
 page.evaluate('location.hash="recipe"');page.wait_for_selector('#dayrecipePick');assert page.locator('#dayrecipePick option').count()==76
 page.fill('#dayrecipeq','Baung Bakar');assert page.locator('#dayrecipePick option').count()==3
 page.select_option('#dayrecipePick','dayak-recipe-2025-6');assert '154,76 mg' in page.locator('#dayrecipeDetail').inner_text()
 page.select_option('#dayrecipePick','dayak-recipe-2026-25');assert 'Belum diketahui' in page.locator('#dayrecipeDetail').inner_text()
 page.fill('#dayrecipeq','Sayur Asam Tempoyak Ikan Patin');page.select_option('#dayrecipePick','dayak-recipe-2025-1');page.on('dialog',lambda d:d.accept());page.click('#dayrecipeLoad');assert page.locator('#rows .row-item').count()==14
 assert page.input_value('#portions')=='3'
 for row in page.locator('#rows .row-item').all():
  i=row.get_attribute('data-row');assert page.input_value('#rv'+i)=='' and page.input_value('#rs'+i)==''
  if page.input_value('#rn'+i)=='Garam':assert page.input_value('#ro'+i)=='' and page.input_value('#ra'+i)==''
  if page.input_value('#rn'+i)=='Ikan Patin':assert page.input_value('#ro'+i)=='250' and page.input_value('#ra'+i)=='250'
 page.fill('#dayrecipeq','Sangan Wadi');page.select_option('#dayrecipePick','dayak-recipe-2026-8');assert page.locator('#dayrecipeLoad').is_disabled()
 print('B18-03 recipe source, quantity, blank sodium and preservation guards PASS',flush=True)
 for width in [1440,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   for route,selector in [('database','#dayfoodq'),('recipe','#dayrecipePick')]:
    page.evaluate('(r)=>location.hash=r',route);page.wait_for_selector(selector)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,theme,route)
   print('B18-04 layout PASS',width,theme,flush=True)
 print('PAGE ERRORS',errors,flush=True);assert not errors;b.close()
