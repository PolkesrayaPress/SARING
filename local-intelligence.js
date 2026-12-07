/* Alpha21: source-specific discovery only. No numeric inference or species identification. */
const normalize=s=>String(s??'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();
const same=(a,b)=>normalize(a)===normalize(b);
// Values transcribed from uploaded TKPI Final 30April2018 Katalog.pdf, column NATRIUM (mg/100 g BDD).
// Distinct preparations remain distinct. These are references, not new verified food records.
export const LOCAL_REFERENCES=Object.freeze([
 ['DR099','Kalakai, segar',7,39,'KZGMI-2001',['kalakai','kelakai','daun kalakai']],
 ['DR105','Kecombrang, segar',47,39,'KZGPI-1990',['kecombrang']],
 ['DR138','Rebung, segar',3,40,'KZGMI-2001',['rebung','ujau']],
 ['DR152','Tekokak, segar',3,41,'DABM-1964',['tekokak','terong pipit','rimbang pipit']],
 ['DR155','Terong asam, segar',3,41,'KZGMI-2001',['terong asam','rimbang','rimbang (terong asam)']],
 ['DR165','Umbut rotan',8,41,'KZGMI-2001',['umbut rotan','singkah uwei']],
 ['DP055','Sayur umbut rotan',256,44,'KZGMI-2001',['sayur umbut rotan','juhu singkah uwei'],true],
 ['GR011','Ikan baung, segar',32,57,'KZGMI-2001',['ikan baung','lauk baung']],
 ['GR013','Ikan Belida, segar',41,57,'KZGMI-2001',['ikan belida','ikan pipih']],
 ['GR053','Ikan patin, segar',77,59,'KZGMI-2001',['ikan patin','lauk patin']],
 ['GR056','Ikan saluang, segar',51,59,'KZGMI-2001',['ikan saluang','lauk saluang']],
 ['GP055','Betok wadi, masakan',69,62,'KZGMI-2001',['betok wadi','wadi ikan betok'],true]
].map(([code,name,sodium_mg,page,origin,aliases,prepared=false])=>Object.freeze({code,name,sodium_mg,page,printedPage:page-8,origin,aliases:Object.freeze(aliases),prepared,basis:'100g',review_status:'perlu telaah'})));
export const localReferenceSource=r=>`TKPI Final 30 April 2018, PDF hlm. ${r.page} (cetak ${r.printedPage}), ${r.code}, ${r.origin}; ${r.name}, mg/100 g bagian dapat dimakan`;
// Search expansions are only discovery. Restrict phrase identity to whole token sequences; don't equate fresh/fermented or roots/leaves.
const variants=Object.freeze([['kalakai','kelakai'],['bajei','bajey'],['tampuyak','tempoyak'],['tekokak','terong pipit','rimbang pipit'],['singkah uwei','umbut rotan'],['ujau','rebung'],['bilungka','tantimun','timun'],['segau','sawi dayak'],['pundang','ikan asin'],['haruan','ikan gabus'],['rimbang','terong asam']]);
function expand(q){const n=normalize(q);if(!n)return [''];return [...new Set([n,...variants.filter(g=>g.some(x=>same(x,n))).flat().map(normalize)])];}
const contains=(text,q)=>{const n=normalize(text);return q.split(' ').every(t=>n.includes(t));};
export function searchLocalFoods(rows,query='',edition='all',availability='all'){
 const qs=expand(query);return rows.filter(r=>(edition==='all'||r.edition===edition)&&(availability==='all'||(availability==='known'&&r.sodium_mg!==null)||(availability==='unknown'&&r.sodium_mg===null)||(availability==='identity'&&!r.nutrients.length))&&qs.some(q=>contains([r.name,...r.aliases,r.id,r.ref].join(' '),q)));
}
export function searchLocalRecipes(rows,query='',edition='all',mode='name',availability='all'){
 const qs=expand(query);return rows.filter(r=>(edition==='all'||r.edition===edition)&&(availability==='all'||(availability==='loadable'&&!r.blocked)||(availability==='blocked'&&r.blocked))&&qs.some(q=>mode==='ingredient'?r.ingredients.some(i=>contains(i.name,q)):contains(r.name,q)));
}
export function searchLocalReferences(query=''){
 const qs=expand(query);return LOCAL_REFERENCES.filter(r=>qs.some(q=>contains([r.code,r.name,...r.aliases].join(' '),q)));
}
// Only exact curated ingredient strings; no fuzzy/broad guesses. Prepared entries excluded from recipe suggestions.
export function ingredientReferences(name){return LOCAL_REFERENCES.filter(r=>!r.prepared&&[r.name,...r.aliases].some(n=>same(n,name)));}
export function localAudit(foods,recipes){return {foods:foods.length,foodKnown:foods.filter(r=>r.sodium_mg!==null).length,foodUnknown:foods.filter(r=>r.sodium_mg===null).length,identityOnly:foods.filter(r=>!r.nutrients.length).length,recipes:recipes.length,recipeKnown:recipes.filter(r=>r.sodium_mg!==null).length,blocked:recipes.filter(r=>r.blocked).length,ingredients:recipes.reduce((n,r)=>n+r.ingredients.length,0),references:LOCAL_REFERENCES.length};}
export function referenceCaution(r){return r.code==='GP055'?'Nilai tabel untuk masakan tertentu. Wadi berbeda antar proses; jangan menganggap ini nilai semua wadi atau mengubah garam pengawetan.':r.prepared?'Masakan jadi; jangan gunakan sebagai angka bahan mentah.':'Periksa jenis, bagian yang dimakan dan kondisi segar/olahan. Angka tabel bukan pengukuran pangan Anda.';}
