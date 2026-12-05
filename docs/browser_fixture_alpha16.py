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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.set_default_timeout(5000);page.route('**/*',lambda r: r.fulfill(path=str(root/'assets/photos'/r.request.url.rsplit('/',1)[-1]),content_type='image/webp') if r.request.url.startswith('https://saring-fixture.invalid/assets/photos/') and (root/'assets/photos'/r.request.url.rsplit('/',1)[-1]).is_file() else r.abort());errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000)
 print('BF01 catalog and home render PASS')
 def go(route):
  page.evaluate('(r)=>location.hash=r',route)
  page.wait_for_timeout(100)
  assert page.locator('#view h1').count()==1,route
 for route in ['vision','hidden','calculator','database','intelligence','compare','recipe','budget','umami','diary','literacy','family','research','guide','faq','about','products']:
  go(route);print('BF02 route',route,'PASS',page.locator('#view h1').inner_text())
 go('vision');page.locator('#raw').fill('Takaran saji 35 g\nJumlah sajian per kemasan 2\nNatrium 380 mg');page.locator('#extract').click();assert page.locator('#na').input_value()=='380';assert page.locator('#servingSize').input_value()=='35';assert page.locator('#pack').input_value()=='2';page.locator('#name').fill('Contoh label');page.locator('#amount').fill('2');page.locator('#confirmed').check();page.locator('#analyze').click();assert '760 mg' in page.locator('#out').inner_text();page.get_by_role('button',name='Rencanakan sebelum makan').click();page.locator('#planned').wait_for();assert page.locator('#planned').input_value()=='760';assert page.locator('#previous').input_value()=='';page.locator('#previous').fill('850');page.locator('#project').click();assert 'Total harian belum dapat dipastikan' in page.locator('#out').inner_text();page.locator('#completeDay').check();page.locator('#project').click();assert '1.610 mg' in page.locator('#out').inner_text();assert '390 mg' in page.locator('#out').inner_text();print('BF03 vision -> plan with complete/partial guards PASS')
 go('calculator');page.locator('#calcname').fill('Contoh makanan');page.locator('#value').fill('500');page.locator('#basis').select_option('100g');page.locator('#unit').select_option('g');page.locator('#qty').fill('50');page.locator('#source').fill('Label contoh');page.locator('#confirm').check();page.locator('#calc').click();assert '250 mg' in page.locator('#out').inner_text();page.locator('#qty').fill('60');page.get_by_role('button',name='Siapkan catatan makan').click();assert 'Hitung ulang' in page.locator('#out').inner_text();page.locator('#confirm').check();page.locator('#calc').click();page.get_by_role('button',name='Siapkan catatan makan').click();page.locator('#actual').wait_for();assert page.locator('#na').input_value()=='300';assert not page.locator('#actual').is_checked();page.locator('#save').click();assert 'Centang' in page.locator('#out').inner_text();print('BF04 stale result rejected; diary draft requires confirmation PASS')
 go('database');page.locator('#dbsource').select_option('CNF');page.locator('#search').fill('kecap');assert 'soy sauce' in page.locator('#records').inner_text().lower();print('BF05 actual dataset bilingual search PASS')
 go('recipe');page.locator('#demo').click();page.locator('#assume').check();page.locator('#simulate').click();assert '496,5 mg' in page.locator('#out').inner_text();page.get_by_role('button',name='Rencanakan sebelum makan').click();page.locator('#planned').wait_for();assert page.locator('#planned').input_value()=='496.5';print('BF06 recipe -> plan PASS')
 go('intelligence');page.locator('#fisource').select_option('TKPI');page.locator('#fiquery').fill('nasi');page.get_by_role('button',name='Pilih pangan').first.click();page.locator('#fiqty0').fill('100');page.locator('#firok0').check();page.locator('#ficomplete').check();page.locator('#ficonfirm').check();page.locator('#ficalculate').click();assert 'total tidak dapat dipastikan' in page.locator('#out').inner_text();page.get_by_role('button',name='Rencanakan sebelum makan').click();page.locator('#planned').wait_for();assert page.locator('#planned').input_value()=='';print('BF07 review-candidate food plan -> unknown draft PASS')
 go('compare');page.locator('#nameA').fill('A');page.locator('#nameB').fill('B');page.locator('#sourceA').fill('Label A');page.locator('#sourceB').fill('Label B');page.locator('#naA').fill('400');page.locator('#naB').fill('250');page.locator('#same').check();page.locator('#cmp').click();assert '150 mg' in page.locator('#out').inner_text();print('BF08 comparable label results PASS')
 go('products');page.locator('#productSearch').fill('0089686010947');page.locator('[data-product-index]').first.wait_for();page.locator('[data-product-index]').first.click();assert 'Indomie Mi Goreng Original' in page.locator('#productDetail').inner_text();assert 'Natrium: belum diketahui' in page.locator('#productDetail').inner_text();page.get_by_role('button',name='Periksa label produk').click();page.locator('#name').wait_for();assert page.locator('#name').input_value()=='Indomie Mi Goreng Original';assert page.locator('#na').input_value()=='';assert not page.locator('#confirmed').is_checked();print('BP01 product -> label with unknown sodium PASS')
 go('products');page.locator('#productSearch').fill('0089686010947');page.locator('[data-product-index]').first.click();page.get_by_role('button',name='Isi angka dari label').click();page.locator('#calcname').wait_for();assert page.locator('#value').input_value()=='';assert page.locator('#source').input_value()=='';assert not page.locator('#confirm').is_checked();page.locator('#value').fill('380');page.locator('#qty').fill('2');page.locator('#source').fill('Label contoh sintetis');page.locator('#confirm').check();page.locator('#calc').click();assert '760 mg' in page.locator('#out').inner_text();page.get_by_role('button',name='Rencanakan sebelum makan').click();page.locator('#planned').wait_for();assert page.locator('#planned').input_value()=='760';print('BP02 product -> manual label calculation -> plan PASS')
 go('products');page.locator('#productSearch').fill('0089686010947');page.locator('[data-product-index]').first.click();page.get_by_role('button',name='Bandingkan sebagai produk A').click();page.locator('#nameA').wait_for();assert page.locator('#nameA').input_value()=='Indomie Mi Goreng Original';go('products');page.locator('#productSearch').fill('0089686010527');page.locator('[data-product-index]').first.click();page.get_by_role('button',name='Bandingkan sebagai produk B').click();page.locator('#nameB').wait_for();assert page.locator('#nameA').input_value()=='Indomie Mi Goreng Original';assert page.locator('#nameB').input_value()=='Indomie Mi Instan Kari Ayam 70 gr';assert page.locator('#naA').input_value()=='' and page.locator('#naB').input_value()=='';print('BP03 two product names retained, no sodium auto-filled PASS')
 go('products');page.locator('#productSearch').fill('0070177051174');page.locator('[data-product-index]').first.click();assert 'Komposisi belum tersedia' in page.locator('#productDetail').inner_text();page.get_by_role('button',name='Periksa daftar bahan').click();page.locator('#text').wait_for();assert page.locator('#text').input_value()=='';print('BP04 missing composition stays blank PASS')
 page.mouse.move(0,0);go('home');assert page.locator('.photo-tile').count()==4;assert page.locator('#loadPhotos').count()==0
 for width in [1440,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(theme)=>document.documentElement.dataset.theme=theme',theme)
   for i in range(4):
    im=page.locator('.photo-tile img').nth(i);im.scroll_into_view_if_needed();page.wait_for_function('(i)=>{const e=document.querySelectorAll(".photo-tile img")[i];return e.complete&&e.naturalWidth>0&&e.parentElement.classList.contains("loaded")}',arg=i,timeout=8000)
    assert im.is_visible()
   assert page.locator('.photo-action').count()==4
   assert page.locator('.photo-credit a').count()==10
   assert page.locator('.photo-attribution[open]').count()==0
   assert not page.locator('.photo-credit').first.is_visible()
   print('BP05 local image decode/render and credits PASS',width,theme)
 # actual responsive row grouping, hover and keyboard access
 for width in [1440,1100,768,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   rows=page.locator('.module-grid .module').evaluate_all("es=>es.map(e=>({top:Math.round(e.getBoundingClientRect().top),bg:getComputedStyle(e).backgroundImage}))")
   assert len(rows)==12
   groups={}
   for r in rows:groups.setdefault(r['top'],set()).add(r['bg'])
   assert all(len(g)==1 for g in groups.values()),(width,theme,groups)
   assert len(groups)==12 or len({next(iter(g)) for g in groups.values()})>1,(width,theme,groups)
   print('BP07 same row colors PASS',width,theme,'rows',len(groups))
 page.set_viewport_size({'width':1440,'height':900})
 first=page.locator('.photo-tile .photo-media').first;first.scroll_into_view_if_needed();page.mouse.move(0,0);first.hover();assert first.locator('details').evaluate('(e)=>e.open');assert first.locator('.photo-credit').is_visible();page.mouse.move(0,0);assert not first.locator('details').evaluate('(e)=>e.open');print('BP08 hover opens/closes credits PASS')
 first.locator('summary').focus();page.keyboard.press('Enter');assert first.locator('details').evaluate('(e)=>e.open');page.keyboard.press('Enter');assert not first.locator('details').evaluate('(e)=>e.open');print('BP09 keyboard toggles credits PASS')
 page.set_viewport_size({'width':390,'height':900});page.mouse.move(0,0);first.locator('summary').scroll_into_view_if_needed();cdp=page.context.new_cdp_session(page);cdp.send('Emulation.setTouchEmulationEnabled',{'enabled':True,'maxTouchPoints':1})
 def tap_credit():
  r=first.locator('summary').bounding_box();cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':r['x']+r['width']/2,'y':r['y']+r['height']/2}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});page.wait_for_timeout(150)
 tap_credit();assert first.locator('details').evaluate('(e)=>e.open');tap_credit();assert not first.locator('details').evaluate('(e)=>e.open');cdp.send('Emulation.setTouchEmulationEnabled',{'enabled':False});print('BP10 touch toggle PASS')
 assert 'Foto nyata dari Wikimedia Commons' not in page.locator('#view').inner_text();assert all(len(t)>100 for t in page.locator('.photo-action p').all_text_contents());print('BP11 copy and description PASS')
 page.route('**/assets/photos/label-gizi.webp',lambda r:r.abort());go('guide');go('home');page.locator('.photo-tile').first.scroll_into_view_if_needed();page.wait_for_function('document.querySelector(".photo-tile .photo-frame span").textContent==="Foto belum tersedia"',timeout=8000);assert page.locator('.photo-action').count()==4;print('BP06 failed image fallback retains action links PASS')
 # New hero/layout/navigation tests on actual source.
 page.unroute('**/assets/photos/label-gizi.webp');go('home')
 for width in [1440,1100,768,390]:
  page.set_viewport_size({'width':width,'height':900})
  for theme in ['light','dark']:
   page.evaluate('(t)=>document.documentElement.dataset.theme=t',theme)
   page.locator('.hero-photo').scroll_into_view_if_needed();page.wait_for_function('document.querySelector(".hero-photo img").naturalWidth>0')
   assert not page.locator('.sidebar').is_visible()
   assert page.locator('.quick-nav').is_visible()
   assert page.locator('.quick-nav [aria-current=page]').get_attribute('href')=='#home'
   assert page.locator('.daily-value').inner_text().strip()=='Catatan belum dapat dibuka'
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   if False:
    page.evaluate('scrollTo(0,0)');page.screenshot(path=str(root/'docs'/f'HOME_ALPHA16_{width}_{theme}.png'),full_page=True,animations='disabled')
   print('H01 hero decode, full width home, nav, empty diary and no overflow PASS',width,theme)
 page.locator('#showModules').evaluate('(e)=>e.click()');assert page.locator('#home-modules').evaluate('(e)=>e===document.activeElement')
 assert page.locator('.quick-nav a[href="#vision"]').count()==1;go('vision');page.locator('#raw').wait_for();assert page.locator('.sidebar').is_visible();assert page.locator('.quick-nav [aria-current=page]').get_attribute('href')=='#vision';print('H02 module anchor, header href and hash route PASS (fixture; link click navigation blocked)')
 print('PAGE ERRORS',errors);assert not errors; b.close()
