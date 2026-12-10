import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import crypto from 'node:crypto';
const read=p=>fs.readFileSync(new URL('../'+p,import.meta.url));
test('H30 local distinct hero, personal credit, cache and selected photo hash',()=>{const a=read('app.js').toString(),sw=read('sw.js').toString(),m=JSON.parse(read('docs/PHOTO_ASSETS_ALPHA30.json')).find(x=>x.route==='hero');const b=read(m.path);assert.equal(crypto.createHash('sha256').update(b).digest('hex'),m.sha256);assert.equal(b.toString('ascii',8,12),'WEBP');assert.ok(a.includes('data-photo="./'+m.path+'"'));assert.ok(a.includes('width="'+m.width+'" height="'+m.height+'"'));assert.ok(a.includes(m.credit));assert.ok(a.includes(m.rights));assert.ok(sw.includes("'./"+m.path+"'"));assert.notEqual(crypto.createHash('sha256').update(read('assets/photos/catatan-makan.webp')).digest('hex'),m.sha256);assert.doesNotMatch(a,/Kandhi Bharata|pexels\.com/);});
