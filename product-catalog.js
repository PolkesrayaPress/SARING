import {detect} from './core.js';
export const PRODUCT_COUNT=9266;
export async function loadProducts(fetcher=fetch){
 const m=await fetcher('./assets/products/manifest.json');if(!m.ok)throw Error('Daftar produk belum dapat dimuat.');const manifest=await m.json();
 if(manifest.count!==PRODUCT_COUNT||!Array.isArray(manifest.files)||manifest.files.length!==10)throw Error('Daftar produk belum lengkap.');
 const groups=await Promise.all(manifest.files.map(async(f,i)=>{const path='./assets/products/products-'+String(i+1).padStart(2,'0')+'.json';if(f.path!==path)throw Error('File produk tidak sesuai.');const r=await fetcher(path);if(!r.ok)throw Error('Sebagian daftar produk belum tersedia.');const rows=await r.json();if(!Array.isArray(rows)||rows.length!==f.count)throw Error('Jumlah data produk tidak sesuai.');return rows}));
 const rows=groups.flat(), ids=new Set();for(const r of rows){if(!r||typeof r.barcode!=='string'||!r.barcode||ids.has(r.barcode)||r.natrium_mg!==null||!['name','brand','category','ingredients','language'].every(k=>typeof r[k]==='string'))throw Error('Data produk tidak sesuai.');ids.add(r.barcode)}if(rows.length!==PRODUCT_COUNT)throw Error('Daftar produk belum lengkap.');return rows;
}
export function searchProducts(rows,query,limit=30){const q=String(query).normalize('NFKC').trim().toLowerCase();if(!q)return {count:0,records:[]};const exact=rows.find(x=>x.barcode===q);if(exact)return {count:1,records:[exact]};const tokens=q.split(/\s+/);const matches=rows.filter(x=>{const s=[x.name,x.brand,x.category,x.barcode].join(' ').normalize('NFKC').toLowerCase();return tokens.every(t=>s.includes(t))});return {count:matches.length,records:matches.slice(0,Math.min(50,limit))}}
export function compositionHits(r){return detect(r.ingredients)}
