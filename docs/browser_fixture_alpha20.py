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



 # Source image bowl bounds in 720 x 960 photo (visually inspected original).
 # Conservative bounding rectangle, in source pixels.
 bowl=[94,266,644,818]
 for width in [1440,1100,768,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   page.wait_for_function("Array.from(document.querySelectorAll('[data-photo]')).every(x=>x.naturalWidth>0)")
   info=page.locator('img[data-photo="./assets/photos/catatan-makan.webp"]').evaluate("""el=>{let a=el.getBoundingClientRect(),f=el.parentElement.getBoundingClientRect(),s=getComputedStyle(el);return {a:{x:a.x,y:a.y,w:a.width,h:a.height},f:{x:f.x,y:f.y,w:f.width,h:f.height},pos:s.objectPosition,fit:s.objectFit,nw:el.naturalWidth,nh:el.naturalHeight,overflow:document.documentElement.scrollWidth>innerWidth+1,frames:[...document.querySelectorAll('.photo-grid .photo-frame')].map(x=>({top:x.getBoundingClientRect().top,h:x.getBoundingClientRect().height}))}}""")
   a,f=info['a'],info['f'];scale=max(a['w']/info['nw'],a['h']/info['nh']);ox=(a['w']-info['nw']*scale)*.5;oy=(a['h']-info['nh']*scale)*.76
   x1,y1,x2,y2=bowl; bounds=[a['x']+ox+x1*scale,a['y']+oy+y1*scale,a['x']+ox+x2*scale,a['y']+oy+y2*scale]
   assert info['pos']=='50% 76%' and info['fit']=='cover' and not info['overflow'],info
   assert bounds[0]>=f['x']-1 and bounds[1]>=f['y']-1 and bounds[2]<=f['x']+f['w']+1 and bounds[3]<=f['y']+f['h']+1,(info,bounds)
   assert abs((bounds[0]+bounds[2])/2-(f['x']+f['w']/2))<=f['w']*.03
   assert abs((bounds[1]+bounds[3])/2-(f['y']+f['h']/2))<=f['h']*.03
   for row in info['frames']:
    for other in info['frames']:
     if abs(row['top']-other['top'])<2:assert abs(row['h']-other['h'])<2,(row,other)
   print('B20',width,theme,'PASS',json.dumps(info),flush=True)
   if width in [1440,390]:
    page.locator('.photo-tile').last.screenshot(path='/mnt/data/SARING-alpha20-catat-'+str(width)+'-'+theme+'.png',timeout=5000)
 print('PAGE ERRORS',errors,flush=True);assert not errors;b.close()
