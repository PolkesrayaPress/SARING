"""RC3 isolated DOM integration fixture; no network, no actual browser storage or service worker tests.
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
html=(root/'index.html').read_text();html=re.sub(r'<script\s+type="module"[^>]*>\s*</script>','',html);html=re.sub(r'<link\b[^>]*>',lambda m:m[0] if 'href="./style.css?v=' in m[0] else '',html)
html=html.replace("<head>",'<head><base href="https://saring-fixture.invalid/">',1)
assets={ './'+str(x.relative_to(root)):json.loads(x.read_text()) for x in (root/'assets').rglob('*.json')}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'style.css'),content_type='text/css') if r.request.url=='https://saring-fixture.invalid/style.css?v=1.0.0-rc3' else r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);assert page.locator('link[href="./style.css?v=1.0.0-rc3"]').count()==1;page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{close(){},transaction(name,mode){const tx={objectStore(){return {get(){const q={};setTimeout(()=>{q.result=structuredClone(window.__fixtureState);q.onsuccess();if(mode==='readonly')tx.oncomplete()},0);return q},put(v){setTimeout(()=>{window.__fixtureState=structuredClone(v);tx.oncomplete()},0)}}},abort(){setTimeout(()=>tx.onabort(),0)}};return tx}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('''()=>{const d=new Date(),today=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');window.__fixtureState={schema_version:'1.0',diary:[],goals:[],research:[],foods:[],menuPlans:[{id:'test-plan',date:today,meal:'pagi',category:'pokok',name:'Rencana uji',amount:100,unit:'g',basis:'100g',value:200,source:'fixture',confirmed:true}]}}''');page.evaluate("()=>{const data={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>data[k]??null,setItem:(k,v)=>data[k]=String(v)}})}");page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000);page.on('dialog',lambda d:d.accept())

 def route(r):
  page.evaluate('(r)=>location.hash=r',r);page.wait_for_function('(r)=>document.body.dataset.route===r',arg=r)
 def mode(m):
  page.locator('#audience').select_option(m);page.wait_for_function('(m)=>document.body.dataset.audience===m',arg=m)
  assert page.evaluate("localStorage.getItem('saring-audience')")==m
 def setfield(k,v):page.locator('#'+k).fill(str(v))
 def expectfit():assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth})')

 staging=Path(sys.argv[2]).read_bytes()
 for w in [1440,768,390]:
  page.set_viewport_size({'width':w,'height':900})
  for theme in ['light','dark']:
   if page.locator('html').get_attribute('data-theme')!=theme:page.locator('#theme').click()
   if page.locator('body').get_attribute('data-audience')!='public':mode('public')
   route('products');assert page.locator('#harvestFile').count()==0
   mode('professional');route('products');assert page.locator('#harvestFile').count()==1
   page.locator('#harvestFile').set_input_files({'name':'staging.json','mimeType':'application/json','buffer':staging});page.locator('#harvestLoad').click();page.wait_for_function("document.querySelector('#harvestStatus').textContent.includes('328 record')")
   page.locator('#harvestQuery').fill('Masako');page.locator('[data-harvest-row]').first.click();assert '610 mg' in page.locator('#harvestDetail').inner_text()
   page.locator('#harvestQty').fill('5');page.locator('#harvestCalc').click();assert 'Periksa label asli' in page.locator('#harvestCalcResult').inner_text()
   page.locator('#harvestConfirm').check();page.locator('#harvestCalc').click();assert '1.525 mg' in page.locator('#harvestCalcResult').inner_text();expectfit()
   page.locator('#harvestSource').select_option('gizipedia');assert page.locator('[data-harvest-row]').count()==0
   page.locator('#harvestFile').set_input_files({'name':'broken.json','mimeType':'application/json','buffer':b'{broken'});page.locator('#harvestLoad').click();page.wait_for_function("document.querySelector('#harvestStatus').textContent.includes('File ditolak')");assert page.locator('[data-harvest-row]').count()==0
   mode('public');assert page.locator('#harvestFile').count()==0;assert page.evaluate('window.__fixtureState.menuPlans.length===1 && window.__fixtureState.diary.length===0');expectfit()
   print('RC3',w,theme,'import 328, source, search, confirmation, calculation, invalid JSON, mode and fixture state PASS',flush=True)
 assert not errors,errors
 print('RC3 no page errors PASS',flush=True)
 b.close()
