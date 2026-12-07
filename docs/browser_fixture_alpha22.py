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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{transaction(){return {objectStore(){return {get(){const q={result:undefined};setTimeout(()=>q.onsuccess(),0);return q}}}}}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000)



 page.evaluate('location.hash="database"');page.wait_for_selector('#dayfoodstatus');page.select_option('#dayfoodstatus','known');assert page.locator('#dayfoodResults > details > summary').count()==16
 page.fill('#dayfoodq','kelakai');assert page.locator('#dayfoodResults > details > summary').count()==1
 page.locator('summary').filter(has_text='Rujukan tambahan dari tabel TKPI').click();page.fill('#localrefq','DR165');assert '8 mg' in page.locator('#localrefResults').inner_text();page.fill('#localrefq','DP055');assert '256 mg' in page.locator('#localrefResults').inner_text();print('B21-01 local search, status, source code PASS',flush=True)
 page.evaluate('location.hash="recipe"');page.wait_for_selector('#dayrecipemode');page.select_option('#dayrecipemode','ingredient');page.fill('#dayrecipeq','kelakai');assert page.locator('#dayrecipePick option').count()>3
 page.fill('#dayrecipeq','');page.select_option('#dayrecipestatus','blocked');assert page.locator('#dayrecipePick option').count()==7
 page.select_option('#dayrecipePick','dayak-recipe-2026-8');assert page.locator('#dayrecipeLoad').is_disabled();page.select_option('#dayrecipestatus','loadable');assert page.locator('#dayrecipePick option').count()==70
 page.select_option('#dayrecipePick','dayak-recipe-2025-1');page.on('dialog',lambda d:d.accept());page.click('#dayrecipeLoad');assert page.locator('#rows > .row-item').count()==14
 row=page.locator('#rows > .row-item').filter(has=page.locator('[data-local-ref="GR053"]'));i=row.get_attribute('data-row');assert page.input_value('#ro'+i)=='250';assert page.input_value('#rv'+i)==''
 row.locator('summary').click();row.locator('[data-local-ref="GR053"]').click();assert page.input_value('#rs'+i).startswith('TKPI Final');assert page.input_value('#rv'+i)=='';assert page.input_value('#rb'+i)=='100g';assert page.input_value('#ro'+i)=='250';assert not page.locator('#assume').is_checked()
 page.fill('#rn'+i,'Ikan asin patin');page.fill('#rv'+i,'111');row.locator('[data-local-ref="GR053"]').click();assert page.input_value('#rv'+i)=='111';assert 'Nama bahan telah berubah' in page.locator('#out').inner_text()
 page.fill('#rn'+i,'Ikan Patin');page.select_option('#ru'+i,'ml');row.locator('[data-local-ref="GR053"]').click();assert page.input_value('#ro'+i)=='' and page.input_value('#ra'+i)=='';assert page.input_value('#rv'+i)=='' and page.input_value('#ru'+i)=='g'
 print('B21-02 recipe filters, blocked recipes, manual source and unit protection PASS',flush=True)
 page.evaluate('location.hash="database"');page.wait_for_selector('#dayfoodview');page.select_option('#dayfoodview','visual');page.fill('#dayfoodq','kalakai');page.locator('.atlas-figure img').first.scroll_into_view_if_needed();page.wait_for_function("document.querySelector('.atlas-figure img').naturalWidth>0");assert page.locator('.atlas-tile').count()>=1
 page.fill('#dayfoodq','talas');assert 'Foto belum tersedia' in page.locator('#dayfoodResults').inner_text();print('B22-01 atlas photo and missing fallback PASS',flush=True)
 page.evaluate('location.hash="recipe"');page.wait_for_selector('#dayrecipePick');page.select_option('#dayrecipePick','dayak-recipe-2026-23');page.locator('#dayrecipeDetail img').scroll_into_view_if_needed();page.wait_for_function("document.querySelector('#dayrecipeDetail img').naturalWidth>0");page.select_option('#dayrecipePick','dayak-recipe-2025-1');assert 'Foto belum tersedia' in page.locator('#dayrecipeDetail').inner_text();print('B22-02 recipe photo and edition separation PASS',flush=True)
 for width in [1440,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme);page.evaluate('location.hash="database"');page.wait_for_selector('#dayfoodview');page.select_option('#dayfoodview','visual');page.fill('#dayfoodq','kalakai');page.locator('.atlas-figure img').first.scroll_into_view_if_needed();page.wait_for_function("document.querySelector('.atlas-figure img').naturalWidth>0");assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');page.locator('.atlas-tile').first.screenshot(path=str(root/'docs'/f'ATLAS_{width}_{theme}.png'));print('B22-03 visual layout PASS',width,theme,flush=True)
 assert not errors,errors;print('PAGE ERRORS',errors,flush=True);b.close()
