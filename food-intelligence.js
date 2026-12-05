/* SARING Food Intelligence Engine v0.4.3-alpha7. Pure functions; no AI-generated numeric values. */
import {foodRecord,required,sodium,total} from './core.js';
export const portionReferences=Object.freeze([
 {id:'rice-small',name:'Nasi putih, porsi kecil',grams:100,source:'Buku Foto Makanan SKMI 2014, halaman cetak 19 / PDF 21'},
 {id:'rice-medium',name:'Nasi putih, porsi sedang',grams:200,source:'Buku Foto Makanan SKMI 2014, halaman cetak 19 / PDF 21'},
 {id:'rice-large',name:'Nasi putih, porsi besar',grams:300,source:'Buku Foto Makanan SKMI 2014, halaman cetak 19 / PDF 21'},
 {id:'carp-medium',name:'Ikan mas goreng sedang (22 × 7 cm)',grams:120,source:'Buku Foto Makanan SKMI 2014, halaman cetak 5 / PDF 7'},
 {id:'soup-example',name:'Sayur sup, contoh 1 mangkuk',grams:250,source:'Buku Foto Makanan SKMI 2014, halaman cetak 6 / PDF 8'}
].map(Object.freeze));
const normalize=s=>String(s??'').normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();
export function sourceGroup(r){let id=String(r.id).toLowerCase();if(id.startsWith('nutrisurvey-'))return 'NutriSurvey';if(id.startsWith('tkpi'))return 'TKPI';if(id.startsWith('andrafarm')||id.startsWith('andra-'))return 'AndraFarm';if(id.startsWith('cnf'))return 'CNF';if(id.startsWith('usda'))return 'USDA';if(id.startsWith('fda'))return 'FDA';return 'Lainnya'}
export function needsReview(r){return /^(?:tkpi2020-|nutrisurvey-id-|andra-tkpi2019-)/i.test(String(r.id)) || /telaah lokal|perlu telaah|belum terverifikasi|belum diverifikasi|belum divalidasi|local.review|zero_ambiguous|conflict/i.test(String(r.status));}
export function searchFoods(records,query,{source='all',limit=50}={}){if(!Array.isArray(records)||records.length>29810)throw Error('Database di luar batas');if(!Number.isInteger(limit)||limit<1||limit>100)throw Error('Batas hasil tidak valid');let q=normalize(query);if(q.length>200)throw Error('Kata pencarian terlalu panjang');let tokens=q.split(' ').filter(Boolean);let hits=[];for(let r of records){if(source!=='all'&&sourceGroup(r)!==source)continue;let name=normalize(r.name),id=normalize(r.id);if(tokens.length&&!tokens.every(t=>name.includes(t)||id.includes(t)))continue;let score=!q?0:name===q?3:name.startsWith(q)?2:name.includes(q)?1:0;hits.push({record:r,score})}hits.sort((a,b)=>b.score-a.score||a.record.name.localeCompare(b.record.name,'id')||a.record.id.localeCompare(b.record.id));return {count:hits.length,records:hits.slice(0,limit).map(x=>x.record)};}
export function edibleWeight({amount,weightBasis,bddPercent}){let q=required(amount,{positive:true,max:100000});if(weightBasis==='edible'){if(bddPercent!==null&&bddPercent!==undefined&&bddPercent!=='')throw Error('BDD tidak boleh diterapkan lagi pada berat bersih');return q}if(weightBasis!=='gross')throw Error('Jenis berat tidak valid');let b=required(bddPercent,{positive:true,max:100});return q*b/100;}
export function analyzeFoodPlan(rows,{representation,confirmed,allComponentsKnown}={}){
 if(confirmed!==true)throw Error('Konfirmasi identitas, takaran, sumber dan komposisi terlebih dahulu.');
 if(!['whole','ingredients'].includes(representation))throw Error('Pilih pendekatan utuh atau rincian bahan.');
 if(!Array.isArray(rows)||!rows.length||rows.length>50)throw Error('Masukkan 1–50 bahan.');
 if(representation==='whole'&&rows.length!==1)throw Error('Mode pangan utuh hanya satu record; jangan gabungkan dengan komponen resep yang sama.');
 let details=rows.map(row=>{
  if(row.confirmed!==true)throw Error('Konfirmasi setiap pangan.');
  let r=foodRecord(row.food);let q=required(row.amount,{positive:true,max:100000}),unit=row.unit;
  if(unit==='g'){q=edibleWeight({amount:q,weightBasis:row.weightBasis,bddPercent:row.bddPercent});}else if(row.weightBasis!=='edible'||(row.bddPercent!==null&&row.bddPercent!==undefined&&row.bddPercent!==''))throw Error('BDD hanya untuk gram.');
  let estimate=sodium(r.sodium_mg,r.basis,q,unit);
  let review=needsReview(r);return {id:r.id,name:r.name,source:r.source,status:r.status,quantity:q,unit,sodium_mg:review?null:estimate,reason:review?'Kandidat telaah, tidak digunakan':estimate===null?'Nilai natrium belum tersedia':null};
 });
 let values=details.map(x=>x.sodium_mg);if(allComponentsKnown!==true)values.push(null);let sum=total(values);return {...sum,details,allComponentsKnown:allComponentsKnown===true,representation};
}
