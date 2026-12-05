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

 assert page.locator('.daily-value').inner_text().strip()=='Belum ada catatan'
 for width in [1440,1100,768,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>{document.documentElement.dataset.theme=t}',theme)
   page.wait_for_function('document.querySelector(".hero-photo img").naturalWidth>0')
   page.mouse.move(0,0);page.evaluate('scrollTo(0,0)')
   m=page.evaluate('''()=>{const h=document.querySelector('.editorial-hero'),i=h.querySelector('img'),c=h.querySelector('.hero-copy');let a=i.getBoundingClientRect(),b=c.getBoundingClientRect(),s=getComputedStyle(i);return {image:[a.x,a.y,a.width,a.height],copy:[b.x,b.y,b.width,b.height],natural:[i.naturalWidth,i.naturalHeight],fit:s.objectFit,position:s.objectPosition,overflow:document.documentElement.scrollWidth>innerWidth+1,src:i.dataset.photo}}''')
   assert m['natural']==[1672,941] and m['src'].endswith('/hero-nasi-campur.webp') and not m['overflow'],m
   x,y,w,h=m['image']; cx,cy,cw,ch=m['copy']; iw,ih=m['natural']; scale=(min if m['fit']=='contain' else max)(w/iw,h/ih); dx=x+w-iw*scale; dy=y+(h-ih*scale)/2
   # Conservative visually inspected plate bounds in uploaded landscape photo.
   plate=(dx+iw*scale*.42,dy+ih*scale*.01,dx+iw*scale*.97,dy+ih*scale*.98)
   assert plate[0]>=x-1 and plate[2]<=x+w+1 and plate[1]>=y-1 and plate[3]<=y+h+1,(width,theme,m,plate)
   if width>850: assert cx+cw<=plate[0]+1,(width,theme,m,plate)
   else: assert cy+ch<=y+1,(width,theme,m,plate)
   assert ih*scale/h>=.95,(width,theme,m)
   print('H17 layout PASS',width,theme,json.dumps(m),flush=True)
   if width in [1440,390]: page.locator('.editorial-hero').screenshot(path=str(root/'docs'/f'HERO_ALPHA17_{width}_{theme}.jpg'),type='jpeg',quality=88,animations='disabled',timeout=5000)
 page.set_viewport_size({'width':1440,'height':900});page.mouse.move(0,0);page.locator('.hero-visual').hover(position={'x':1000,'y':100});assert page.locator('.hero-visual details').evaluate('(e)=>e.open');page.mouse.move(0,0);assert not page.locator('.hero-visual details').evaluate('(e)=>e.open');page.locator('.hero-visual summary').focus();page.keyboard.press('Enter');assert page.locator('.hero-visual .photo-credit').is_visible();page.keyboard.press('Enter');assert not page.locator('.hero-visual details').evaluate('(e)=>e.open');print('H17 attribution hover and keyboard PASS',flush=True)
 page.route('**/assets/photos/hero-nasi-campur.webp',lambda r:r.abort());page.evaluate('location.hash="guide"');page.wait_for_timeout(100);page.evaluate('location.hash="home"');page.wait_for_function('document.querySelector(".hero-photo span").textContent==="Foto belum tersedia"');assert page.locator('.hero-actions a[href="#vision"]').is_visible();print('H17 failure fallback PASS',flush=True)
 print('PAGE ERRORS',errors,flush=True);assert not errors;b.close()
