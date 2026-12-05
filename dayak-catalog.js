import {foodRecord} from './core.js';
export const DAYAK_FOOD_COUNT=85, DAYAK_RECIPE_COUNT=75;
export const bookName=e=>e==='2026'?'Warisan Pangan Dayak Kalimantan Tengah (2026)':'Dari Huma ke Dapur (2025)';
export const bookSource=r=>'Yetti Wira Citerawati SY dan Anisa Silvianti, '+bookName(r.edition)+', '+r.ref;
export function validateDayak(foods,recipes){
 for(const [rows,count] of [[foods,DAYAK_FOOD_COUNT],[recipes,DAYAK_RECIPE_COUNT]]){
  if(!Array.isArray(rows)||rows.length!==count||new Set(rows.map(r=>r.id)).size!==count)throw Error('Jumlah atau ID katalog Dayak tidak sesuai');
  for(const r of rows)if(!r.id.startsWith('dayak-')||!r.name||!r.ref||!['2025','2026'].includes(r.edition)||r.review_status!=='perlu telaah'||!Array.isArray(r.nutrients)||!(r.sodium_mg===null||(Number.isFinite(r.sodium_mg)&&r.sodium_mg>=0)))throw Error('Data Dayak tidak sesuai');
 }
 for(const r of recipes)if(!Array.isArray(r.ingredients)||!r.ingredients.length||r.ingredients.some(x=>!x.name||typeof x.quantity!=='string')||!(r.portions===null||(Number.isInteger(r.portions)&&r.portions>0))||typeof r.blocked!=='boolean')throw Error('Data resep tidak sesuai');
 return {foods,recipes,reviewFoods:foods.filter(f=>['100g','serving'].includes(f.basis)).map(f=>foodRecord({id:f.id,name:f.name+(f.aliases.length?' ('+f.aliases.join(', ')+')':''),basis:f.basis,sodium_mg:f.sodium_mg,source:bookSource(f),status:'perlu telaah',notes:(f.origin||'')+' '+f.notes+' | Data buku, periksa identitas dan basis.'}))};
}
export async function loadDayak(fetcher=fetch){const read=async name=>{const r=await fetcher('./assets/datasets/'+name);if(!r.ok)throw Error('Katalog pangan lokal belum tersedia');return r.json()};return validateDayak(...await Promise.all(['dayak-foods.json','dayak-recipes.json'].map(read)));}
const norm=s=>String(s??'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();
export function searchDayak(rows,query='',edition='all'){const tokens=norm(query).split(' ').filter(Boolean);return rows.filter(r=>(edition==='all'||r.edition===edition)&&tokens.every(t=>norm([r.name,...(r.aliases||[])].join(' ')).includes(t)));}
export function recipeTemplate(r){if(r.blocked)throw Error('Resep ini memerlukan pemeriksaan tahap pengawetan atau pilihan bumbu. Gunakan bahan siap masak yang terverifikasi; jangan mengubah garam pengawet.');return r.ingredients.map(x=>{const q=x.quantity.trim();let m=q.match(/^(\d+(?:[.,]\d+)?)\s*(g|gram|ml)$/i);if(!m&&/^\d+(?:[.,]\d+)?$/.test(q)&&/\(g\)/i.test(x.quantity_header))m=[q,q,'g'];const amount=m?Number(m[1].replace(',','.')):'';const unit=m&&m[2].toLowerCase()==='ml'?'ml':'g';return {name:x.name,value:'',before:amount,after:amount,source:'',basis:unit,unit,template:true,original:q,group:x.group};});}
