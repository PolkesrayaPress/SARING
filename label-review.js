// Optional local session only, not trusted or published catalogue data.
import {validGTIN} from './scan.js';
export const MAX_LABEL_FILE=5_000_000;
export const MAX_LABEL_ROWS=5000;
const clean=(v,max,optional=false)=>{if(typeof v!=='string'||v.length>max||(!optional&&!v.trim())||/[\u0000-\u001f\u007f]/.test(v))throw Error('Teks sumber atau identitas tidak valid.');return v.trim()};
const key=r=>r.padStart(14,'0');
export function reviewLabels(text){
 if(typeof text!=='string'||new TextEncoder().encode(text).length>MAX_LABEL_FILE)throw Error('File harus JSON maksimal 5 MB.');
 const obj=JSON.parse(text);if(!obj||obj.schema_version!=='1.0'||!Array.isArray(obj.records)||obj.records.length>MAX_LABEL_ROWS)throw Error('Skema atau jumlah data label tidak sesuai.');
 const seen=new Set();return obj.records.map((r,i)=>{try{
 if(!r||typeof r!=='object'||Array.isArray(r)||!validGTIN(r.barcode))throw Error('Barcode GTIN tidak valid.');
 const k=key(r.barcode);if(seen.has(k))throw Error('Barcode ganda atau padanan UPC/EAN.');seen.add(k);
 if(r.confirmed!==true)throw Error('Konfirmasi pembacaan label wajib.');
 if(!['serving','package','100g','100ml'].includes(r.basis))throw Error('Basis label tidak valid.');
 if(r.sodium_mg!==null&&(typeof r.sodium_mg!=='number'||!Number.isFinite(r.sodium_mg)||r.sodium_mg<0||r.sodium_mg>100000))throw Error('Natrium harus mg numerik atau null.');
 if(!['as_sold','as_prepared'].includes(r.product_state))throw Error('Kondisi pangan wajib jelas.');
 if(!['label_photo','manufacturer','licensed_dataset'].includes(r.source_type))throw Error('Jenis sumber tidak valid.');
 if(!['personal_review','permission_confirmed','open_license'].includes(r.permission))throw Error('Status izin tidak valid.');
 const source=clean(r.source,1000),sourceDate=clean(r.source_date,10);if(!/^\d{4}-\d{2}-\d{2}$/.test(sourceDate)||!Number.isFinite(Date.parse(sourceDate))||new Date(sourceDate).toISOString().slice(0,10)!==sourceDate)throw Error('Tanggal sumber tidak valid.');
 const serving=r.serving_size;if(serving!==null&&(typeof serving!=='number'||!Number.isFinite(serving)||serving<=0||serving>100000))throw Error('Takaran saji tidak valid.');
 if(serving===null?r.serving_unit!==null:!['g','ml'].includes(r.serving_unit))throw Error('Satuan takaran saji tidak valid.');
 return Object.freeze({barcode:r.barcode,name:clean(r.name,250),brand:clean(r.brand,150,true),ingredients:clean(r.ingredients,10000,true),sodium_mg:r.sodium_mg,basis:r.basis,product_state:r.product_state,serving_size:serving,serving_unit:r.serving_unit,source_type:r.source_type,source,source_date:sourceDate,permission:r.permission,confirmed:true});
 }catch(e){throw Error('Baris '+(i+1)+': '+e.message)}});
}
export function findReviewLabels(rows,query){const q=String(query).normalize('NFKC').trim().toLowerCase();if(!q)return [];if(validGTIN(q))return rows.filter(r=>key(r.barcode)===key(q));return rows.filter(r=>[r.name,r.brand,r.barcode].join(' ').normalize('NFKC').toLowerCase().includes(q)).slice(0,30);}
export const SOURCE_LINKS=Object.freeze([
 ['NilaiGizi.id','https://www.nilaigizi.id/','Produk Indonesia; izin unduh massal belum dikonfirmasi.'],
 ['Gizipedia','https://gizipedia.id/products','Katalog lokal; periksa data dan izin.'],
 ['Cek BPOM','https://cekbpom.pom.go.id/produk-pangan-olahan','Identitas/registrasi dan pencarian komposisi; bukan jaminan angka natrium.'],
 ['USDA Branded Foods','https://fdc.nal.usda.gov/download-datasets/','Unduhan terbuka; cocokkan negara, varian dan barcode.'],
 ['Shelfpedia Indonesia','https://shelfpedia.com/id-id/data/','Turunan OFF, ODbL; bukan sumber independen.'],
 ['FatSecret Indonesia','https://www.fatsecret.co.id/kalori-gizi/','Referensi; izin penyimpanan dan redistribusi perlu diperiksa.'],
 ['Global Nutrition Database','https://resolvetosavelives.org/healthier-food/global-nutrition-database/ndb/indonesia/','Penelitian natrium Indonesia; minta data tingkat produk dan izin.'],
 ['CISDI','https://www.cisdi.org/riset-dan-publikasi/publikasi/studi-nutrient-profile-models','Studi produk kemasan; data mentah dan izin perlu diminta.']
].map(Object.freeze));
