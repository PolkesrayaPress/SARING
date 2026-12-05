import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import crypto from 'node:crypto';
const read=p=>fs.readFileSync(new URL('../'+p,import.meta.url));
test('H17 local distinct hero, credit, cache and exact selected bytes',()=>{const a=read('app.js').toString(),sw=read('sw.js').toString(),m=JSON.parse(read('docs/HERO_ASSET_ALPHA17.json'));const b=read(m.file);assert.equal(crypto.createHash('sha256').update(b).digest('hex'),m.sha256);assert.equal(b.toString('ascii',8,12),'WEBP');assert.match(a,/data-photo="\.\/assets\/photos\/hero-nasi-campur\.webp"/);assert.match(a,/Kandhi Bharata · Pexels/);assert.match(a,/Komposisi dan sudut foto disunting dengan AI/);assert.ok(sw.includes("'./"+m.file+"'"));assert.notEqual(crypto.createHash('sha256').update(read('assets/photos/catatan-makan.webp')).digest('hex'),m.sha256);});
