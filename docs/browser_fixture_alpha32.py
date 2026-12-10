"""Alpha32 isolated homepage DOM integration fixture; no network, no actual browser storage or service worker tests.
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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'style.css'),content_type='text/css') if r.request.url=='https://saring-fixture.invalid/style.css?v=0.8.4-alpha32' else r.fulfill(path=str(root/'assets/icon.svg'),content_type='image/svg+xml') if r.request.url.endswith('/assets/icon.svg') else (r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else (r.fulfill(path=str(root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/food-atlas/') and (root/'assets/food-atlas'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort())));errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);assert page.locator('link[href="./style.css?v=0.8.4-alpha32"]').count()==1;page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate("""()=>{Object.defineProperty(window,'indexedDB',{configurable:true,value:{open(){const r={result:{close(){},transaction(name,mode){const tx={objectStore(){return {get(){const q={};setTimeout(()=>{q.result=structuredClone(window.__fixtureState);q.onsuccess();if(mode==='readonly')tx.oncomplete()},0);return q},put(v){setTimeout(()=>{window.__fixtureState=structuredClone(v);tx.oncomplete()},0)}}},abort(){setTimeout(()=>tx.onabort(),0)}};return tx}}};setTimeout(()=>r.onsuccess(),0);return r}}})}""");page.evaluate('''()=>{const d=new Date(),today=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');window.__fixtureState={schema_version:'1.0',diary:[],goals:[],research:[],foods:[],menuPlans:[{id:'test-plan',date:today,meal:'pagi',category:'pokok',name:'Rencana uji',amount:100,unit:'g',basis:'100g',value:200,source:'fixture',confirmed:true}]}}''');page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000);page.on('dialog',lambda d:d.accept())

 page.mouse.move(0,0)
 page.locator('.photo-grid').scroll_into_view_if_needed()
 page.wait_for_function("document.querySelectorAll('.photo-frame.loaded img').length===5",timeout=10000)
 for width in [1440,768,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,theme,'overflow')
   frames=page.locator('.photo-frame.loaded img')
   assert frames.count()==5
   result=frames.evaluate_all("""imgs=>imgs.map(i=>{let r=i.getBoundingClientRect(),f=i.parentElement.getBoundingClientRect(),s=getComputedStyle(i),p=getComputedStyle(i.parentElement),hero=i.closest('.hero-photo')!==null;return {hero,loaded:i.complete&&i.naturalWidth>0,fit:s.objectFit,pos:s.objectPosition,scale:s.transform==='none'?1:new DOMMatrixReadOnly(s.transform).a,scaleY:s.transform==='none'?1:new DOMMatrixReadOnly(s.transform).d,clip:p.overflow,frameRatio:f.width/f.height,full:r.width>=f.width-1&&r.height>=f.height-1,photoRatio:i.naturalWidth/i.naturalHeight}})""")
   assert len(result)==5 and all(x['loaded'] and x['full'] and x['clip']=='hidden' and abs(x['scale']-x['scaleY'])<.0001 for x in result),result
   hero=next(x for x in result if x['hero']);cards=[x for x in result if not x['hero']]
   assert hero['fit']=='contain' and abs(hero['scale']-(1.3 if width>850 else 1.17))<.001,hero
   assert all(x['fit']=='cover' and x['scale']==1 and abs(x['frameRatio']-4/3)<.02 for x in cards),cards
   assert [x['pos'] for x in cards]==['50% 47%','50% 45%','50% 48%','50% 34%'],cards
   if width>850:
    assert page.evaluate("document.querySelector('.hero-copy').getBoundingClientRect().right<=document.querySelector('.hero-visual').getBoundingClientRect().left+1")
   else:
    assert page.evaluate("document.querySelector('.hero-copy').getBoundingClientRect().bottom<=document.querySelector('.hero-visual').getBoundingClientRect().top+1")
   assert page.locator('.photo-grid .photo-image-link').evaluate_all("a=>a.map(x=>x.getAttribute('href'))")==['#vision','#recipe','#products','#diary']
   assert page.locator('.photo-credit').count()==5
   assert all('Yetti Wira Citerawati SY, S.Pd., S.Gz., M.Pd.' in x and 'Dokumentasi pribadi' in x for x in page.locator('.photo-credit').all_text_contents())
   page.locator('.hero-visual .photo-attribution summary').focus()
   page.keyboard.press('Enter')
   assert page.locator('.hero-visual details').get_attribute('open') is not None
   page.keyboard.press('Enter')
   assert page.locator('.hero-visual details').get_attribute('open') is None
   page.locator('.hero-visual .photo-attribution summary').evaluate('e=>e.blur()')
   page.evaluate('window.scrollTo(0,0)')
   # Actual raster sampling: source crop must match both edges and interior.
   for card in page.locator('.photo-grid .photo-frame.loaded').all():
    img=card.locator('img'); path=img.get_attribute('data-photo'); pos=img.evaluate("i=>getComputedStyle(i).objectPosition"); px,py=[float(v.rstrip('%'))/100 for v in pos.split()]
    card.scroll_into_view_if_needed();page.mouse.move(0,0)
    actual=Image.open(io.BytesIO(card.screenshot())).convert('RGB'); source=Image.open(root/path).convert('RGB');w,h=actual.size; sw,sh=source.size; scale=max(w/sw,h/sh);cw,ch=w/scale,h/scale; x=(sw-cw)*px;y=(sh-ch)*py
    expected=source.resize((w,h),Image.Resampling.BILINEAR,box=(x,y,x+cw,y+ch))
    errors2=[]
    for xf in (.035,.13,.48,.87,.965):
     for yf in (.38,.60,.82):
      cx,cy=int(w*xf),int(h*yf);box=(cx-3,cy-3,cx+4,cy+4);a=ImageStat.Stat(actual.crop(box)).mean;e=ImageStat.Stat(expected.crop(box)).mean;errors2.append(sum(abs(u-v) for u,v in zip(a,e))/3)
    assert max(errors2)<35 and sum(errors2)/len(errors2)<12,(width,theme,path,errors2)
    print('PIX32',width,theme,path,'mean/max',round(sum(errors2)/len(errors2),2),round(max(errors2),2),'PASS',flush=True)
   if width in (1440,390):
    page.locator('.photo-grid').screenshot(path=str(root/'docs'/f'HOME32_CARDS_{width}_{theme}.png'))
   print('B32',width,theme,'4 cover 4:3, hero uniform scale, credit keyboard, routes, layout PASS',flush=True)
 assert not errors,errors
 print('B32 no page errors PASS')
 b.close()
