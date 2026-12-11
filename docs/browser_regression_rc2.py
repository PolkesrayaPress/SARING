"""Alpha34 isolated regulatory DOM integration fixture; no network, no actual browser storage or service worker tests.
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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'style.css'),content_type='text/css') if r.request.url=='https://saring-fixture.invalid/style.css?v=1.0.0-rc2' else r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);assert page.locator('link[href="./style.css?v=1.0.0-rc2"]').count()==1;page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{close(){},transaction(name,mode){const tx={objectStore(){return {get(){const q={};setTimeout(()=>{q.result=structuredClone(window.__fixtureState);q.onsuccess();if(mode==='readonly')tx.oncomplete()},0);return q},put(v){setTimeout(()=>{window.__fixtureState=structuredClone(v);tx.oncomplete()},0)}}},abort(){setTimeout(()=>tx.onabort(),0)}};return tx}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('''()=>{const d=new Date(),today=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');window.__fixtureState={schema_version:'1.0',diary:[],goals:[],research:[],foods:[],menuPlans:[{id:'test-plan',date:today,meal:'pagi',category:'pokok',name:'Rencana uji',amount:100,unit:'g',basis:'100g',value:200,source:'fixture',confirmed:true}]}}''');page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000);page.on('dialog',lambda d:d.accept());page.locator('#audience').select_option('professional');page.wait_for_function("document.body.dataset.audience==='professional'")

 page.evaluate("location.hash='vision'")
 page.locator('#reg34').wait_for()
 for w in [1440,768,390]:
  page.set_viewport_size({'width':w,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   for k,v in [('regFormat','bpom2026'),('regGroup','general'),('regBasis','serving')]: page.locator('#'+k).select_option(v)
   page.locator('#regMg').fill('210');page.locator('#regConfirm').check();page.locator('#regCalc').click()
   assert '14%' in page.locator('#regOut').inner_text()
   page.locator('#regMg').fill('100');assert not page.locator('#regConfirm').is_checked();assert page.locator('#regOut').is_hidden()
   page.locator('#regFormat').select_option('legacy');page.locator('#regConfirm').check();page.locator('#regCalc').click();assert 'Konfirmasi' in page.locator('#regOut').inner_text()
   for k,v in [('nlCategory','drink'),('nlBasis','ready100ml'),('nlSweet','none')]:page.locator('#'+k).select_option(v)
   for k,v in [('nlSugar','7'),('nlSodium','120'),('nlFat','0.5')]:page.locator('#'+k).fill(v)
   page.locator('#nlConfirm').check();page.locator('#nlCalc').click();assert 'Simulasi level keseluruhan: C' in page.locator('#nlOut').inner_text()
   page.locator('#nlSugar').fill('');page.locator('#nlConfirm').check();page.locator('#nlCalc').click();assert 'belum lengkap' in page.locator('#nlOut').inner_text()
   page.locator('#nlSugar').fill('0.5');page.locator('#nlSodium').fill('5');page.locator('#nlSweet').select_option('natural');page.locator('#nlConfirm').check();page.locator('#nlCalc').click();assert 'tidak memenuhi' in page.locator('#nlOut').inner_text()
   page.locator('#nlCategory').select_option('plainLiquid');page.locator('#nlSweet').select_option('none');page.locator('#nlFat').fill('');page.locator('#nlConfirm').check();page.locator('#nlCalc').click();assert 'Simulasi level keseluruhan: A' in page.locator('#nlOut').inner_text()
   page.locator('#algFullGroup').select_option('general');assert page.locator('#algFullResult tbody tr').count()==39;assert '<300' in page.locator('#algFullResult').inner_text();page.locator('#algFullGroup').select_option('infant0');assert '—' in page.locator('#algFullResult').inner_text()
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,theme,'overflow')
   assert page.evaluate('window.__fixtureState.diary.length===0 && window.__fixtureState.menuPlans.length===1')
   print('RC1-REG',w,theme,'ALG/Nutri-Level/invalidations/layout/state PASS',flush=True)
 page.evaluate("location.hash='products'");page.locator('#labelReviewFile').wait_for()
 row={'barcode':'0089686010947','name':'<img src=x onerror=alert(1)> contoh sintetis','brand':'','ingredients':'garam','sodium_mg':210,'basis':'serving','product_state':'as_sold','serving_size':80,'serving_unit':'g','source_type':'label_photo','source':'fixture sintetis','source_date':'2026-12-11','permission':'personal_review','confirmed':True}
 for w in [1440,768,390]:
  page.set_viewport_size({'width':w,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   payload=json.dumps({'schema_version':'1.0','records':[row]}).encode()
   page.locator('#labelReviewFile').set_input_files({'name':'test.json','mimeType':'application/json','buffer':payload});page.locator('#labelReviewLoad').click();page.wait_for_function("document.querySelector('#labelReviewStatus').textContent.includes('1 baris lolos')")
   page.locator('#labelReviewSearch').fill('089686010947');assert '210 mg' in page.locator('#labelReviewResults').inner_text();assert page.locator('#labelReviewResults img').count()==0
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   page.locator('#labelReviewFile').set_input_files({'name':'bad.json','mimeType':'application/json','buffer':b'{bad'});page.locator('#labelReviewLoad').click();page.wait_for_function("document.querySelector('#labelReviewStatus').textContent.includes('File ditolak')");assert page.locator('#labelReviewResults article').count()==0
   print('RC1-LABEL',w,theme,'import/search/escaping/rejection/layout PASS',flush=True)
 page.evaluate("location.hash='home'");page.evaluate("location.hash='products'");page.locator('#labelReviewStatus').wait_for();assert 'Belum ada file' in page.locator('#labelReviewStatus').inner_text()
 assert page.evaluate('window.__fixtureState.diary.length===0 && window.__fixtureState.menuPlans.length===1')
 assert not errors,errors
 print('RC1-REG no page errors PASS')
 b.close()
