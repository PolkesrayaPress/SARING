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
export function sourceGroup(r){let id=String(r.id).toLowerCase();if(id.startsWith('dayak-'))return 'Pangan lokal Dayak';if(id.startsWith('nutrisurvey-'))return 'NutriSurvey';if(id.startsWith('tkpi'))return 'TKPI';if(id.startsWith('andrafarm')||id.startsWith('andra-'))return 'AndraFarm';if(id.startsWith('cnf'))return 'CNF';if(id.startsWith('usda'))return 'USDA';if(id.startsWith('fda'))return 'FDA';return 'Lainnya'}
export function needsReview(r){return /^(?:dayak-|tkpi2020-|nutrisurvey-id-|andra-tkpi2019-)/i.test(String(r.id)) || /telaah lokal|perlu telaah|belum terverifikasi|belum diverifikasi|belum divalidasi|local.review|zero_ambiguous|conflict/i.test(String(r.status));}
// Search aliases are discovery aids only; original food names and sources stay intact.
const aliases=Object.freeze({nasi:['rice'],beras:['rice'],ayam:['chicken'],ikan:['fish'],daging:['meat','beef'],sapi:['beef','cow'],telur:['egg','eggs'],susu:['milk'],keju:['cheese'],roti:['bread'],kentang:['potato','potatoes'],wortel:['carrot','carrots'],pisang:['banana','bananas'],apel:['apple','apples'],garam:['salt'],kecap:['soy sauce'],terasi:['shrimp paste'],udang:['shrimp','prawn'],gula:['sugar'],mie:['mi','noodle','noodles'],mi:['mie','noodle','noodles'],bayam:['spinach'],jagung:['corn','maize'],mentah:['raw'],rebus:['boiled'],goreng:['fried'],kering:['dried','dry'],asin:['salted'],putih:['white'],tempe:['tempeh'],tahu:['tofu'],kaldu:['broth','stock'],saus:['sauce'],kacang:['bean','beans','nut','nuts']});
function oneEdit(a,b){if(Math.abs(a.length-b.length)>1)return false;let i=0,j=0,d=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue}if(++d>1)return false;if(a.length>=b.length)i++;if(b.length>=a.length)j++;}return d+(a.length-i)+(b.length-j)<=1;}
export function searchFoods(records,query,{source='all',limit=50}={}){if(!Array.isArray(records)||records.length>29878)throw Error('Database di luar batas');if(!Number.isInteger(limit)||limit<1||limit>100)throw Error('Batas hasil tidak valid');let q=normalize(query);if(q.length>200)throw Error('Kata pencarian terlalu panjang');let tokens=q.split(' ').filter(Boolean),hits=[],fallback=[];for(let r of records){if(source!=='all'&&sourceGroup(r)!==source)continue;let name=normalize(r.name),id=normalize(r.id),words=name.split(' ');let direct=tokens.every(t=>name.includes(t)||id.includes(t));if(direct){hits.push({record:r,score:!q?0:name===q||id===q?5:name.startsWith(q)?4:name.includes(q)?3:2});continue}let match=tokens.every(t=>words.includes(t)||id.includes(t)||(aliases[t]||[]).some(a=>(' '+name+' ').includes(' '+a+' ')));if(match){hits.push({record:r,score:1});continue}if(tokens.length===1&&q.length>=5&&q.length<=30&&words.some(w=>w.length>=5&&oneEdit(q,w)))fallback.push({record:r,score:0});}let fuzzy=hits.length===0&&fallback.length>0;if(fuzzy)hits=fallback;hits.sort((a,b)=>b.score-a.score||a.record.name.localeCompare(b.record.name,'id')||a.record.id.localeCompare(b.record.id));return {count:hits.length,records:hits.slice(0,limit).map(x=>x.record),fuzzy};}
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
