import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';
const read=p=>fs.readFileSync(new URL('../'+p,import.meta.url),'utf8');
test('PH32-01 index references versioned stylesheet and SW precaches exact URL',()=>{const v=JSON.parse(read('package.json')).version;const path='./style.css?v='+v;assert.ok(read('index.html').includes('href="'+path+'"'));assert.ok(read('sw.js').includes("'"+path+"'"));assert.ok(read('sw.js').includes("'./style.css'"));});
