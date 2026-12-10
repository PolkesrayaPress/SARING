"""Alpha28 isolated DOM integration fixture; no network, no actual browser storage or service worker tests.
Loads actual HTML, CSS and ES modules from candidate; relative imports rewritten to data URLs
only inside test. Fetch is replaced with local immutable dataset files. Not deployment evidence.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,base64,sys,json,io
from PIL import Image, ImageDraw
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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{transaction(){const tx={objectStore(){return {get(){const q={result:window.__fixtureState};setTimeout(()=>q.onsuccess(),0);return q},put(v){window.__fixtureState=structuredClone(v);setTimeout(()=>tx.oncomplete(),0)}}}};return tx}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('''()=>{const d=new Date(),today=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');window.__fixtureState={schema_version:'1.0',diary:[],goals:[],research:[],foods:[],menuPlans:[{id:'test-plan',date:today,meal:'pagi',category:'pokok',name:'Rencana uji',amount:100,unit:'g',basis:'100g',value:200,source:'fixture',confirmed:true}]}}''');page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000);page.on('dialog',lambda d:d.accept())


 page.evaluate('location.hash="diary"');page.wait_for_selector('#trendPanel');assert page.locator('.trend-day').count()==7;assert 'Belum diketahui' in page.locator('.trend-metrics').inner_text();assert '200 mg' in page.locator('.trend-day').last.inner_text();assert 'Tidak ada catatan' in page.locator('.trend-day').last.inner_text();assert 'bukan 0 mg' in page.locator('#history').inner_text();print('B28-01 empty actual, planned separately PASS',flush=True)
 page.select_option('#trendPeriod','30');assert page.locator('.trend-day').count()==30
 page.fill('#name','Ikan uji');page.fill('#na','120');page.fill('#source','fixture');page.click('#save');page.wait_for_function("document.querySelector('#trendResults').textContent.includes('120 mg')");page.fill('#name','Belum tahu uji');page.fill('#na','');page.click('#save');page.wait_for_function("document.querySelector('.trend-day:last-child').textContent.includes('1 belum diketahui')");assert '120 mg' in page.locator('.trend-day').last.inner_text();assert 'Ikan uji' in page.locator('#trendResults table').inner_text();page.locator('[data-delete]').first.click();page.wait_for_function("document.querySelector('.trend-day:last-child').textContent.includes('1 nilai belum diketahui')");assert '120 mg' not in page.locator('#trendResults').inner_text();print('B28-02 save, partial, deletion refresh, 30 days PASS',flush=True)
 page.evaluate('location.hash="family"');page.wait_for_selector('#challengeStart');page.click('#challengeStart');page.wait_for_selector('#challengeMark');assert '0/30' in page.locator('#challengeCount').inner_text();page.click('#challengeMark');page.wait_for_function("document.querySelector('#challengeCount').textContent.includes('1/30')");assert page.evaluate('window.__fixtureState.challenge.completed.length')==1;page.evaluate('location.hash="diary"');page.wait_for_selector('#trendPanel');page.evaluate('location.hash="family"');page.wait_for_selector('#challengeCount');assert '1/30' in page.locator('#challengeCount').inner_text();page.click('#challengeMark');page.wait_for_function("document.querySelector('#challengeCount').textContent.includes('0/30')");page.click('#challengeMark');page.wait_for_function("document.querySelector('#challengeCount').textContent.includes('1/30')");page.click('#challengeReset');page.wait_for_function("document.querySelector('#challengeCount').textContent.includes('0/30')");assert len(page.evaluate('window.__fixtureState.diary'))==1;assert len(page.evaluate('window.__fixtureState.menuPlans'))==1;page.locator('#challengePanel summary').click();assert page.locator('.challenge-days li').count()==30;print('B28-03 challenge start, mark, revisit, undo, reset preserves diary and plan PASS',flush=True)
 for route in ['diary','family']:
  page.evaluate('(r)=>location.hash=r',route);page.wait_for_selector('#trendPanel' if route=='diary' else '#challengePanel')
  if route=='diary':page.select_option('#trendPeriod','30')
  else:page.locator('#challengePanel summary').click()
  for width in [1440,768,390]:
   page.set_viewport_size({'width':width,'height':900})
   for theme in ['light','dark']:
    page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(route,width,theme);print('B28-04 layout',route,width,theme,'PASS',flush=True)
 assert not errors,errors;print('PAGE ERRORS',errors,flush=True);b.close()
