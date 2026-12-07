"""Alpha23 isolated DOM integration fixture; no network, no actual browser storage or service worker tests.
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




 brand='Sistem Analisis dan Rekomendasi Interaktif tentang Natrium dan Garam'
 for width in [1440,1100,768,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   assert brand in page.locator('.topbar .brand').inner_text()
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), (width,theme,page.evaluate('document.documentElement.scrollWidth'))
   assert page.locator('.topbar .brand small').is_visible()
   print('B23-01 layout',width,theme,'PASS',flush=True)
 page.evaluate('location.hash="recipe"');page.wait_for_selector('#simulate');page.click('#demo');page.check('#assume');page.click('#simulate');t=page.locator('#recipeTrace');assert 'Garam murni' in t.inner_text() and '786 mg' in t.inner_text() and '12%' in t.inner_text();assert t.locator('tbody tr').count()==3
 print('B23-02 contribution trace and percentage PASS',flush=True)
 page.fill('#rv1','');assert not page.locator('#assume').is_checked();assert not page.locator('#out').is_visible();assert t.inner_text()==''
 page.check('#assume');page.click('#simulate');assert 'Persentase perubahan tidak tersedia' in t.inner_text();assert 'Belum diketahui' in t.inner_text();assert 'total tidak dapat dipastikan' in page.locator('#out').inner_text()
 print('B23-03 stale result and unknown handling PASS',flush=True)
 page.select_option('#ru0','ml');assert page.input_value('#ro0')=='' and page.input_value('#ra0')=='';page.select_option('#rb0','100ml');assert page.input_value('#rv0')=='' and page.input_value('#rs0')==''
 print('B23-04 manual unit and basis guard PASS',flush=True)
 page.select_option('#dayrecipestatus','blocked');page.select_option('#dayrecipePick','dayak-recipe-2026-8');assert page.locator('#dayrecipeLoad').is_disabled();page.select_option('#dayrecipestatus','loadable');page.select_option('#dayrecipePick','dayak-recipe-2025-1');page.on('dialog',lambda d:d.accept());page.click('#dayrecipeLoad');assert 'dayak-recipe-2025-1' in page.locator('#recipeContext').inner_text();assert page.locator('#rows > .row-item').count()==14
 row=page.locator('#rows > .row-item').filter(has=page.locator('[data-local-ref="GR053"]'));i=row.get_attribute('data-row');row.locator('summary').click();row.locator('[data-local-ref="GR053"]').click();assert page.input_value('#rv'+i)=='' and page.input_value('#ro'+i)=='250';assert page.input_value('#rs'+i).startswith('TKPI Final')
 print('B23-05 local recipe ID, sources and blocked template PASS',flush=True)
 assert not errors,errors;print('PAGE ERRORS',errors,flush=True);b.close()
