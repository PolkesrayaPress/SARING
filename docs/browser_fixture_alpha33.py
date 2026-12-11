"""Alpha33 isolated AKG DOM integration fixture; no network, no actual browser storage or service worker tests.
Loads actual HTML, CSS and ES modules from candidate; relative imports rewritten to data URLs
only inside test. Fetch is replaced with local immutable dataset files. Not deployment evidence.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,base64,sys,json,io
from PIL import Image, ImageDraw, ImageStat
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve(); modules={}
def mod(name):
 if name not in modules:
  s=(root/name).read_text();s=re.sub(r"(from\s*['\"])(\./[^'\"]+)(['\"])",lambda m:m[1]+mod(m[2][2:])+m[3],s)
  modules[name]='data:text/javascript;base64,'+base64.b64encode(s.encode()).decode()
 return modules[name]
html=(root/'index.html').read_text();html=re.sub(r'<script\s+type="module"[^>]*>\s*</script>','',html);html=re.sub(r'<link\b[^>]*>',lambda m:m[0] if 'href="./style.css?v=' in m[0] else '',html)
html=html.replace("<head>",'<head><base href="https://saring-fixture.invalid/">',1)
assets={ './'+str(x.relative_to(root)):json.loads(x.read_text()) for x in (root/'assets').rglob('*.json')}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'style.css'),content_type='text/css') if r.request.url=='https://saring-fixture.invalid/style.css?v=0.8.5-alpha33' else r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);assert page.locator('link[href="./style.css?v=0.8.5-alpha33"]').count()==1;page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{close(){},transaction(name,mode){const tx={objectStore(){return {get(){const q={};setTimeout(()=>{q.result=structuredClone(window.__fixtureState);q.onsuccess();if(mode==='readonly')tx.oncomplete()},0);return q},put(v){setTimeout(()=>{window.__fixtureState=structuredClone(v);tx.oncomplete()},0)}}},abort(){setTimeout(()=>tx.onabort(),0)}};return tx}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('''()=>{const d=new Date(),today=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');window.__fixtureState={schema_version:'1.0',diary:[],goals:[],research:[],foods:[],menuPlans:[{id:'test-plan',date:today,meal:'pagi',category:'pokok',name:'Rencana uji',amount:100,unit:'g',basis:'100g',value:200,source:'fixture',confirmed:true}]}}''');page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000);page.on('dialog',lambda d:d.accept())

 page.evaluate("location.hash='budget'")
 page.locator('#akgGroup').wait_for()
 assert page.locator('#akgGroup option').count()==22
 assert page.locator('#akgExtra option').count()==6
 assert 'Belum ada kelompok' in page.locator('#akgResult').inner_text()
 for w in [1440,768,390]:
  page.set_viewport_size({'width':w,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   for key,expected in [('m16','1.700 mg'),('f65','1.200 mg'),('c0','120 mg')]:
    page.locator('#akgGroup').select_option(key)
    assert expected in page.locator('#akgResult').inner_text()
   assert 'ASI eksklusif' in page.locator('#akgResult').inner_text()
   page.locator('#akgGroup').select_option('')
   assert 'Belum ada pilihan' in page.locator('#akgResult').inner_text()
   if not page.locator('#akgExtra').is_visible(): page.get_by_text('Tambahan saat hamil atau menyusui',exact=True).click()
   page.locator('#akgExtra').select_option('l2')
   text=page.locator('#akgExtraResult').inner_text()
   assert '+400 mg' in text and '+0 mg' in text and 'bukan jumlah total' in text
   page.locator('#akgExtra').select_option('p1')
   assert page.locator('#akgExtraResult').inner_text().count('+0 mg')==3
   if not page.get_by_text('Lihat seluruh 21 kelompok AKG',exact=True).locator('..').locator('table').is_visible(): page.get_by_text('Lihat seluruh 21 kelompok AKG',exact=True).click()
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,theme,'overflow')
   assert page.locator('#project').count()==1
   assert page.evaluate('window.__fixtureState.diary.length===0 && window.__fixtureState.menuPlans.length===1')
   print('B33',w,theme,'lookup/addition/empty/layout/state PASS',flush=True)
 page.locator('#akgGroup').select_option('m19')
 page.locator('#akg-title').locator('..').scroll_into_view_if_needed()
 assert not errors,errors
 print('B33 no page errors PASS')
 b.close()
