"""RC2 isolated DOM integration fixture; no network, no actual browser storage or service worker tests.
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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'style.css'),content_type='text/css') if r.request.url=='https://saring-fixture.invalid/style.css?v=1.0.0-rc2' else r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);assert page.locator('link[href="./style.css?v=1.0.0-rc2"]').count()==1;page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{close(){},transaction(name,mode){const tx={objectStore(){return {get(){const q={};setTimeout(()=>{q.result=structuredClone(window.__fixtureState);q.onsuccess();if(mode==='readonly')tx.oncomplete()},0);return q},put(v){setTimeout(()=>{window.__fixtureState=structuredClone(v);tx.oncomplete()},0)}}},abort(){setTimeout(()=>tx.onabort(),0)}};return tx}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('''()=>{const d=new Date(),today=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');window.__fixtureState={schema_version:'1.0',diary:[],goals:[],research:[],foods:[],menuPlans:[{id:'test-plan',date:today,meal:'pagi',category:'pokok',name:'Rencana uji',amount:100,unit:'g',basis:'100g',value:200,source:'fixture',confirmed:true}]}}''');page.evaluate("()=>{const data={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>data[k]??null,setItem:(k,v)=>data[k]=String(v)}})}");page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000);page.on('dialog',lambda d:d.accept())

 def route(r):
  page.evaluate('(r)=>location.hash=r',r);page.wait_for_function('(r)=>document.body.dataset.route===r',arg=r)
 def mode(m):
  page.locator('#audience').select_option(m);page.wait_for_function('(m)=>document.body.dataset.audience===m',arg=m)
  assert page.evaluate("localStorage.getItem('saring-audience')")==m
 def setfield(k,v):page.locator('#'+k).fill(str(v))
 def expectfit():assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),page.evaluate('({width:innerWidth,scroll:document.documentElement.scrollWidth})')
 assert page.locator('body').get_attribute('data-audience')=='public'
 for w in [1440,768,390]:
  page.set_viewport_size({'width':w,'height':900})
  for theme in ['light','dark']:
   
   if page.locator('html').get_attribute('data-theme')!=theme:page.locator('#theme').click()
   route('home');mode('professional');assert page.locator('.module-grid .module').count()==12;assert page.locator('#footerModuleLinks li').count()==12;expectfit();page.locator('.module-grid-shell').screenshot(path=str(root/'docs'/f'PRO_RC2_{w}_{theme}.png')) if w==1440 else None
   mode('public');assert page.locator('.module-grid .module').count()==6;assert page.locator('#footerModuleLinks li').count()==6;assert page.locator('#nav a[href="#research"]').count()==0;expectfit()
   page.locator('.photo-grid').scroll_into_view_if_needed();page.wait_for_function("[...document.querySelectorAll('[data-photo]')].length===5 && [...document.querySelectorAll('[data-photo]')].every(i=>i.complete&&i.naturalWidth>0)");assert page.evaluate("[...document.querySelectorAll('.photo-grid img')].every(i=>getComputedStyle(i).objectFit==='cover')");page.locator('.module-grid-shell').screenshot(path=str(root/'docs'/f'MODE_RC2_{w}_{theme}.png')) if w in [1440,390] else None;page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'docs'/f'HOME_RC2_{w}_{theme}.png')) if w in [1440,390] else None
   route('vision');assert page.locator('#reg34').count()==0;expectfit()
   route('products');assert page.locator('#labelReviewFile').count()==0;assert page.locator('.audience-subnav a[href="#compare"]').count()==1;expectfit()
   route('calculator');assert page.locator('#packagedTool').count()==1
   for k,v in [('pkMg',610),('pkServing',2),('pkAmount',5),('pkPortions',4),('pkSource','Label ilustratif')]:setfield(k,v)
   page.locator('#pkConfirm').check();page.locator('#pkCalculate').click();assert '1.525 mg' in page.locator('#pkOut').inner_text() and '381,25 mg' in page.locator('#pkOut').inner_text();expectfit()
   page.locator('#pkAmountUnit').select_option('ml');assert page.locator('#pkOut').is_hidden();page.locator('#pkConfirm').check();page.locator('#pkCalculate').click();assert 'Satuan berbeda' in page.locator('#pkOut').inner_text()
   route('recipe');page.locator('#ktExample').click();page.locator('#ktConfirm').check();page.locator('#ktCalculate').click();out=page.locator('#ktOut').inner_text();assert '3.930 mg' in out and '3.120 mg' in out and '810 mg' in out and 'Total resep awal: Belum diketahui' in out;expectfit()
   page.locator('#ktSlider').fill('40');assert page.locator('#ktPercent').input_value()=='40';assert page.locator('#ktOut').is_hidden();page.locator('#ktConfirm').check();page.locator('#ktCalculate').click();assert '2.850 mg' in page.locator('#ktOut').inner_text() and '1.080 mg' in page.locator('#ktOut').inner_text()
   if w in [1440,390]:page.locator('#kitchenTool').screenshot(path=str(root/'docs'/f'KITCHEN_RC2_{w}_{theme}.png'))
   page.evaluate("location.hash='research'");page.wait_for_function("document.body.dataset.route==='literacy'");assert page.locator('#code').count()==0
   mode('professional');route('research');assert page.locator('#code').count()==1;route('vision');assert page.locator('#reg34').count()==1 and page.locator('#algFullGroup').count()==1;expectfit()
   route('budget');assert page.get_by_text('AKG Intelligence',exact=False).count()>0;expectfit()
   route('compare');assert page.locator('#scientificTool').count()==1
   setfield('scMg',320);setfield('scEnergy',200);page.locator('#scConfirm').check();page.locator('#scCalculate').click();assert '1.600 mg/kkal' in page.locator('#scOut').inner_text();expectfit()
   route('calculator');assert page.locator('#packagedTool').count()==1;assert page.locator('#calc').is_visible();route('recipe');assert page.locator('#simulate').is_visible();expectfit()
   route('home');mode('public');assert page.evaluate('window.__fixtureState.menuPlans.length===1 && window.__fixtureState.diary.length===0')
   print('RC2',w,theme,'mode, route, calculators, validation, state, layout PASS',flush=True)
 assert not errors,errors
 print('RC2 no page errors PASS',flush=True)
 b.close()
