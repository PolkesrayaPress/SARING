"""Alpha27 isolated DOM integration fixture; no network, no actual browser storage or service worker tests.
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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{transaction(){const tx={objectStore(){return {get(){const q={result:window.__fixtureState};setTimeout(()=>q.onsuccess(),0);return q},put(v){window.__fixtureState=structuredClone(v);setTimeout(()=>tx.oncomplete(),0)}}}};return tx}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000);page.on('dialog',lambda d:d.accept())

 # Real bitmap and canvas, synthetic barcode; native detector deliberately disabled.
 L=['0001101','0011001','0010011','0111101','0100011','0110001','0101111','0111011','0110111','0001011'];R=[''.join('1' if c=='0' else '0' for c in b) for b in L];G=[b[::-1] for b in R];P=['LLLLLL','LLGLGG','LLGGLG','LLGGGL','LGLLGG','LGGLLG','LGGGLL','LGLGLG','LGLGGL','LGGLGL']
 def photo(code):
  bits='0'*10+'101'+''.join((L if P[int(code[0])][i]=='L' else G)[int(c)] for i,c in enumerate(code[1:7]))+'01010'+''.join(R[int(c)] for c in code[7:])+'101'+'0'*10
  im=Image.new('RGB',(len(bits)*4,150),'white');d=ImageDraw.Draw(im)
  for i,c in enumerate(bits):
   if c=='1':d.rectangle((i*4,0,i*4+3,149),fill='black')
  buf=io.BytesIO();im.save(buf,format='PNG');return buf.getvalue()
 def upload(id,name,data):page.locator(id).set_input_files({'name':name,'mimeType':'image/png','buffer':data})
 page.evaluate('window.BarcodeDetector=undefined;location.hash="products"');page.wait_for_selector('#productSearch');page.locator('#view details summary').first.click();upload('#barcodePhoto','test.png',photo('8993071700219'));page.click('#barcodeRead');page.wait_for_function("!document.querySelector('#barcodeUse').disabled");assert '8993071700219' in page.locator('#barcodeStatus').inner_text();assert page.input_value('#productSearch')=='';page.click('#barcodeUse');page.wait_for_function("document.querySelector('#productStatus').textContent.includes('1 hasil barcode tepat')");page.locator('[data-product-index]').first.click();assert 'Natrium: belum diketahui' in page.locator('#productDetail').inner_text();page.get_by_role('button',name='Periksa label produk').click();page.wait_for_selector('#raw');assert page.input_value('#name')=='chicken nuget corn flakes';assert page.input_value('#na')=='' and not page.locator('#confirmed').is_checked();print('B27-01 real pixel fallback, exact catalog lookup and null sodium PASS',flush=True)
 page.evaluate('location.hash="products"');page.wait_for_selector('#productSearch');page.locator('#view details summary').first.click();upload('#barcodePhoto','not-in-catalog.png',photo('4006381333931'));page.click('#barcodeRead');page.wait_for_function("!document.querySelector('#barcodeUse').disabled");page.click('#barcodeUse');assert 'Kode tidak ada dalam katalog' in page.locator('#productStatus').inner_text();upload('#barcodePhoto','bad.png',photo('4006381333932'));page.click('#barcodeRead');page.wait_for_function("document.querySelector('#barcodeStatus').textContent.includes('belum terbaca')");assert page.locator('#barcodeUse').is_disabled();print('B27-02 missing catalog code, invalid checksum and changed photo PASS',flush=True)
 # Text detector fixture intentionally supplies known text, not OCR accuracy evidence.
 page.evaluate('location.hash="vision"');page.wait_for_selector('#raw');page.evaluate("()=>{window.TextDetector=class{async detect(b){return [{rawValue:b.width===460?'Natrium 120 mg':'Natrium 240 mg'}]}}}")
 # Both synthetic barcodes same size, second image intentionally different width.
 im=Image.new('RGB',(300,100),'white');buf=io.BytesIO();im.save(buf,format='PNG');img2=buf.getvalue();page.locator('#photos').set_input_files([{'name':'one.png','mimeType':'image/png','buffer':photo('8993071700219')},{'name':'two.png','mimeType':'image/png','buffer':img2}]);page.click('#ocr');page.wait_for_selector('#ocrReview');assert page.input_value('#raw')=='' and page.input_value('#na')=='';assert '120 mg' in page.input_value('#ocrText');page.select_option('#ocrPick','1');assert '240 mg' in page.input_value('#ocrText');page.click('#ocrUse');assert '240 mg' in page.input_value('#raw') and page.input_value('#na')=='';page.click('#extract');assert page.input_value('#na')=='240' and not page.locator('#confirmed').is_checked();page.fill('#raw','Natrium 1 200 mg');assert page.input_value('#na')=='';page.click('#extract');assert page.input_value('#na')=='';print('B27-03 text adapter fixture, separate review, confirmation and ambiguity PASS',flush=True)
 # Change photo during pending native call: result must not populate new photo.
 page.evaluate("()=>{window.TextDetector=class{async detect(){await new Promise(r=>setTimeout(r,500));return [{rawValue:'Natrium 999 mg'}]}}}")
 upload('#photos','slow.png',img2);page.click('#ocr');upload('#photos','replacement.png',img2);page.wait_for_function("!document.querySelector('#ocr').disabled");assert not page.locator('#ocrReview').is_visible();assert page.input_value('#raw')=='';print('B27-04 stale OCR discarded PASS',flush=True)
 # Native unsupported and missing optional local assets must not produce numeric result.
 page.evaluate('window.TextDetector=undefined');page.click('#ocr');page.wait_for_function("document.querySelector('#ocrout').textContent.includes('belum tersedia')",timeout=10000);assert page.input_value('#na')=='';print('B27-05 missing OCR manual fallback PASS',flush=True)
 for route in ['products','vision']:
  page.evaluate('(r)=>location.hash=r',route);page.wait_for_selector('#barcodeRead' if route=='products' else '#ocr',state='attached')
  if route=='products':page.locator('#view details summary').first.click()
  for width in [1440,768,390]:
   page.set_viewport_size({'width':width,'height':900})
   for theme in ['light','dark']:
    page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(route,width,theme);print('B27-06 layout',route,width,theme,'PASS',flush=True)
 assert not errors,errors;print('PAGE ERRORS',errors,flush=True);b.close()
