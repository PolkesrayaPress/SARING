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
assets={ './'+str(x.relative_to(root)):json.loads(x.read_text()) for x in (root/'assets').rglob('*.json')}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=7000);page=b.new_page();page.route('**/*',lambda r:r.abort());errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.evaluate('(data)=>{window.fetch=async path=>({ok: Object.hasOwn(data,path),json:async()=>structuredClone(data[path])});}',assets);page.evaluate('(url)=>import(url).then(()=>true)',mod('app.js'));page.wait_for_function("document.querySelector('#view').textContent.includes('9.810 data bawaan')",timeout=6000)
 print('BF01 catalog and home render PASS')
 def go(route):
  page.evaluate('(r)=>location.hash=r',route)
  page.wait_for_timeout(100)
  assert page.locator('#view h1').count()==1,route
 for route in ['vision','hidden','calculator','database','intelligence','compare','recipe','budget','umami','diary','literacy','family','research','guide','faq','about']:
  go(route);print('BF02 route',route,'PASS',page.locator('#view h1').inner_text())
 go('vision');page.locator('#raw').fill('Takaran saji 35 g\nJumlah sajian per kemasan 2\nNatrium 380 mg');page.locator('#extract').click();assert page.locator('#na').input_value()=='380';assert page.locator('#servingSize').input_value()=='35';assert page.locator('#pack').input_value()=='2';page.locator('#name').fill('Contoh label');page.locator('#amount').fill('2');page.locator('#confirmed').check();page.locator('#analyze').click();assert '760 mg' in page.locator('#out').inner_text();page.get_by_role('button',name='Rencanakan sebelum makan').click();page.locator('#planned').wait_for();assert page.locator('#planned').input_value()=='760';assert page.locator('#previous').input_value()=='';page.locator('#previous').fill('850');page.locator('#project').click();assert 'Total harian belum dapat dipastikan' in page.locator('#out').inner_text();page.locator('#completeDay').check();page.locator('#project').click();assert '1.610 mg' in page.locator('#out').inner_text();assert '390 mg' in page.locator('#out').inner_text();print('BF03 vision -> plan with complete/partial guards PASS')
 go('calculator');page.locator('#calcname').fill('Contoh makanan');page.locator('#value').fill('500');page.locator('#basis').select_option('100g');page.locator('#unit').select_option('g');page.locator('#qty').fill('50');page.locator('#source').fill('Label contoh');page.locator('#confirm').check();page.locator('#calc').click();assert '250 mg' in page.locator('#out').inner_text();page.locator('#qty').fill('60');page.get_by_role('button',name='Siapkan catatan makan').click();assert 'Hitung ulang' in page.locator('#out').inner_text();page.locator('#confirm').check();page.locator('#calc').click();page.get_by_role('button',name='Siapkan catatan makan').click();page.locator('#actual').wait_for();assert page.locator('#na').input_value()=='300';assert not page.locator('#actual').is_checked();page.locator('#save').click();assert 'Centang' in page.locator('#out').inner_text();print('BF04 stale result rejected; diary draft requires confirmation PASS')
 go('database');page.locator('#dbsource').select_option('CNF');page.locator('#search').fill('kecap');assert 'soy sauce' in page.locator('#records').inner_text().lower();print('BF05 actual dataset bilingual search PASS')
 go('recipe');page.locator('#demo').click();page.locator('#assume').check();page.locator('#simulate').click();assert '496,5 mg' in page.locator('#out').inner_text();page.get_by_role('button',name='Rencanakan sebelum makan').click();page.locator('#planned').wait_for();assert page.locator('#planned').input_value()=='496.5';print('BF06 recipe -> plan PASS')
 go('intelligence');page.locator('#fisource').select_option('TKPI');page.locator('#fiquery').fill('nasi');page.get_by_role('button',name='Pilih pangan').first.click();page.locator('#fiqty0').fill('100');page.locator('#firok0').check();page.locator('#ficomplete').check();page.locator('#ficonfirm').check();page.locator('#ficalculate').click();assert 'total tidak dapat dipastikan' in page.locator('#out').inner_text();page.get_by_role('button',name='Rencanakan sebelum makan').click();page.locator('#planned').wait_for();assert page.locator('#planned').input_value()=='';print('BF07 review-candidate food plan -> unknown draft PASS')
 go('compare');page.locator('#nameA').fill('A');page.locator('#nameB').fill('B');page.locator('#sourceA').fill('Label A');page.locator('#sourceB').fill('Label B');page.locator('#naA').fill('400');page.locator('#naB').fill('250');page.locator('#same').check();page.locator('#cmp').click();assert '150 mg' in page.locator('#out').inner_text();print('BF08 comparable label results PASS')
 print('PAGE ERRORS',errors);assert not errors; b.close()
