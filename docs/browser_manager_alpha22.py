"""Isolated fixture. Uses actual manager modules, JSZip, file inputs, canvas, ZIP downloads. No hosting or live repo."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,sys,json,re,zipfile,io,hashlib
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve();mods={}
def mod(name):
 if name not in mods:
  s=(root/name).read_text();s=re.sub(r"(from\s*['\"])(\./[^'\"]+)(['\"])",lambda m:m[1]+mod(m[2][2:])+m[3],s);mods[name]='data:text/javascript;base64,'+base64.b64encode(s.encode()).decode()
 return mods[name]
assets={'./'+str(p.relative_to(root)):json.loads(p.read_text()) for p in (root/'assets').rglob('*.json')};html=re.sub(r'<script[^>]*>.*?</script>','',(root/'photo-manager.html').read_text());html=re.sub(r'<link[^>]*>','',html)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'],timeout=8000);page=b.new_page(accept_downloads=True);page.set_default_timeout(8000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.add_script_tag(content=(root/'vendor/jszip.min.js').read_text());page.evaluate('(a)=>{window.fetch=async path=>({ok:Object.hasOwn(a,path),json:async()=>structuredClone(a[path])})}',assets);page.evaluate('(u)=>import(u)',mod('photo-manager.js'));page.wait_for_function("!document.getElementById('read').disabled");print('M22-01 manager loads',page.locator('#status').inner_text(),flush=True)
 # Single original local image.
 photo=(root/'assets/food-atlas/dayak-2026-table-1.webp').read_bytes();page.set_input_files('#files',{'name':'dayak-2026-table-1.webp','mimeType':'image/webp','buffer':photo});page.click('#read');page.wait_for_selector('.atlas-import');assert page.locator('.atlas-import select').first.input_value()=='dayak-2026-table-1';assert page.locator('.atlas-import img').evaluate('(e)=>e.naturalWidth>0');page.click('#export');assert 'Lengkapi' in page.locator('#exportStatus').inner_text();print('M22-02 single import and confirmation guard PASS',flush=True)
 # Bulk ZIP from two images, using distinct contents.
 z=io.BytesIO();
 with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED) as f:
  f.writestr('dayak-2026-table-1.webp',photo);f.writestr('dayak-recipe-2026-23.webp',(root/'assets/food-atlas/dayak-recipe-2026-23.webp').read_bytes())
 page.set_input_files('#files',{'name':'photos.zip','mimeType':'application/zip','buffer':z.getvalue()});page.click('#read');page.wait_for_function("document.querySelectorAll('.atlas-import').length===2 && !document.getElementById('export').disabled");assert page.locator('.atlas-import').count()==2;print('M22-03 ZIP bulk import PASS',flush=True)
 for card in page.locator('.atlas-import').all():
  for i,v in enumerate(['Uji lokal','Dokumentasi uji','Fixture']):card.locator('input:not([type=checkbox])').nth(i).fill(v)
  card.locator('input[type=checkbox]').check()
 print('crypto.subtle available',page.evaluate('!!crypto.subtle'),flush=True)
 if page.evaluate('!!crypto.subtle'):
  with page.expect_download(timeout=10000) as d:page.click('#export')
  with zipfile.ZipFile(d.value.path()) as result:
   assert result.testzip() is None;manifest=json.loads(result.read('assets/food-atlas/manifest.json'));assert len(manifest)==119;assert sum(x['credit']=='Uji lokal' for x in manifest)==2
  print('M22-04 export ZIP PASS',flush=True)
 else:
  # Test export/ZIP assembly with digest bridge only; real native digest still not exercised.
  page.expose_function('fixtureDigest',lambda arr:list(hashlib.sha256(bytes(arr)).digest()));page.evaluate("Object.defineProperty(crypto,'subtle',{value:{digest:async (alg,buffer)=>new Uint8Array(await fixtureDigest(Array.from(new Uint8Array(buffer)))).buffer}})")
  with page.expect_download(timeout=10000) as d:page.click('#export')
  with zipfile.ZipFile(d.value.path()) as result:
   assert result.testzip() is None;manifest=json.loads(result.read('assets/food-atlas/manifest.json'));assert len(manifest)==119;changed=[x for x in manifest if x['credit']=='Uji lokal'];assert len(changed)==2
   for x in changed:assert hashlib.sha256(result.read(x['path'])).hexdigest()==x['sha256']
  print('M22-04 ZIP export with digest bridge PASS; native browser digest NOT_RUN',flush=True)
 assert not errors,errors;print('PAGE ERRORS',errors,flush=True);b.close()
