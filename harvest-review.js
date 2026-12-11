// Local, unverified secondary-source records. Never promotes to the bundled product catalogue.
import {packagedSodium} from './nutrition-tools.js';
export const HARVEST_MAX_BYTES=5_000_000;
const SOURCES={gizipedia:['gizipedia.id','/products/'],nilaigizi:['nilaigizi.id','/product/']};
const KEYS=['energy_kcal','fat_g','saturated_fat_g','protein_g','carbohydrate_g','sugar_g','fiber_g','lactose_g','potassium_mg'];
const text=(x,max,optional=false)=>{if(x===null&&optional)return null;if(typeof x!=='string'||x.length>max||(!optional&&!x.trim())||/[\u0000-\u001f\u007f]/.test(x))throw Error('Teks tidak valid.');return x.trim()};
const number=(x,max=100000,positive=false)=>{if(x===null)return null;if(typeof x!=='number'||!Number.isFinite(x)||x<0||x>max||(positive&&x===0))throw Error('Angka tidak valid.');return x};
const sourceURL=(s,v)=>{const u=new URL(text(v,1000));const [host,path]=SOURCES[s];if(u.protocol!=='https:'||![host,'www.'+host].includes(u.hostname)||u.port||u.username||u.password||u.search||u.hash||!u.pathname.startsWith(path)||u.pathname.slice(path.length).replace(/\/$/,'').includes('/')||!u.pathname.slice(path.length).replace(/\/$/,''))throw Error('URL produk tidak valid.');return u.href};
export function readHarvestStaging(raw){
 if(typeof raw!=='string'||new TextEncoder().encode(raw).length>HARVEST_MAX_BYTES)throw Error('File maksimal 5 MB.');
 const obj=JSON.parse(raw);if(obj?.schema_version!=='saring-harvest-staging-1'||obj.status!=='local_review_only'||!Array.isArray(obj.records)||obj.records.length>5000)throw Error('Skema staging tidak sesuai.');
 const seen=new Set(),urls=new Set();return obj.records.map((r,i)=>{try{
 if(!r||!Object.hasOwn(SOURCES,r.source)||r.review_required!==true||r.permission!=='unverified'||r.product_state!=='unknown'||r.basis!=='serving'||r.barcode!==null)throw Error('Kontrak staging tidak sesuai.');
 const id=text(r.id,80);if(!new RegExp('^'+r.source+':[a-f0-9]{20}$').test(id)||seen.has(id))throw Error('ID sumber ganda atau tidak valid.');
 const url=sourceURL(r.source,r.source_url),u=new URL(url),uk=r.source+u.pathname.replace(/\/$/,'');if(urls.has(uk))throw Error('Alamat sumber ganda.');seen.add(id);urls.add(uk);
 const date=text(r.source_date,10);if(!/^\d{4}-\d{2}-\d{2}$/.test(date)||!Number.isFinite(Date.parse(date))||new Date(date).toISOString().slice(0,10)!==date)throw Error('Tanggal sumber tidak valid.');
 const sodium=number(r.sodium_mg),size=number(r.serving_size,100000,true);if(size===null?r.serving_unit!==null:!['g','ml'].includes(r.serving_unit))throw Error('Basis saji tidak lengkap.');
 if(size!==null&&r.serving_unit==='g'&&sodium!==null&&sodium>size*1000)throw Error('Natrium melebihi massa sajian.');
 if(!Array.isArray(r.flags)||r.flags.length>30)throw Error('Flag tidak valid.');const flags=r.flags.map(f=>text(f,100));
 if(!r.nutrients||typeof r.nutrients!=='object')throw Error('Data gizi tidak valid.');const nutrients=Object.fromEntries(KEYS.map(k=>[k,number(r.nutrients[k])]));
 return Object.freeze({id,source:r.source,source_url:url,source_date:date,name:text(r.name,250),brand:text(r.brand,150,true),ingredients:text(r.ingredients,10000,true),bpom:text(r.bpom,80,true),sodium_mg:sodium,serving_size:size,serving_unit:r.serving_unit,serving_text:text(r.serving_text,200,true),servings_per_package:number(r.servings_per_package,100000,true),nutrients,flags});
 }catch(e){throw Error('Baris '+(i+1)+': '+e.message)}});
}
export function searchHarvest(rows,query,source='all'){const q=String(query).normalize('NFKC').toLowerCase().trim().split(/\s+/).filter(Boolean);if(!q.length)return {count:0,records:[]};const matches=rows.filter(r=>(source==='all'||r.source===source)&&q.every(t=>[r.name,r.brand,r.bpom].join(' ').normalize('NFKC').toLowerCase().includes(t)));return {count:matches.length,records:matches.slice(0,30)}}
export function harvestSimulation(r,amount,unit,confirmed){if(confirmed!==true||r.sodium_mg===null||r.serving_size===null||r.flags.some(f=>['sodium_conflict','duplicate_conflict','sodium_mass_review','macro_mass_review','package_servings_mismatch'].includes(f)))throw Error('Periksa label asli dan masukkan data melalui kalkulator utama; kandidat ini belum dapat dihitung.');return packagedSodium({mg:r.sodium_mg,serving:r.serving_size,unit:r.serving_unit,amount,amountUnit:unit,portions:1});}
