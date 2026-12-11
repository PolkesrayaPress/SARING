// PerBPOM 10/2026, Lampiran I, III, V, VI; educational reference only.
import {num,required} from './core.js';
export const BPOM_SOURCE=Object.freeze({name:'Peraturan BPOM Nomor 10 Tahun 2026',url:'https://jdih.pom.go.id/view/slide/1758/10/2026/07a9e29fbc790b3dd342731eb800cde4',effective:'2026-06-17',transition:'2028-06-17'});
export const ALG_SODIUM=Object.freeze([
 ['infant0','Usia 0–5 bulan',120],['infant6','Usia 6–11 bulan',370],['child','Usia 1–3 tahun',1000],['general','Umum',1500],['pregnant','Ibu hamil',1400],['lactating','Ibu menyusui',1400]
].map(([id,label,mg])=>Object.freeze({id,label,mg})));
export const SERVING_EXAMPLES=Object.freeze([
 ['01.1.1','Susu cair plain','100–250 mL',33],['06.4.3','Mi instan','80–180 g',42],['06.8.1','Minuman kedelai cair','100–250 mL',43],['07.2.1','Biskuit','15–50 g',44],['09.2.5','Ikan asin kering','20–50 g',48],['09.2.5','Terasi udang','5–20 g',48],['12.1.1','Garam','0,5–1,5 g',50],['12.2.2','Bumbu siap pakai kering','2–8 g',50],['12.6.2','Saus tiram','5–10 g atau mL',51],['14.1.4.1','Minuman berbasis air berperisa berkarbonat','100–250 mL',53]
].map(([code,name,range,page])=>Object.freeze({code,name,range,page})));
export function labelSodiumPercent({group,basis,mg,confirmed,format}){
 if(confirmed!==true||format!=='bpom2026')throw Error('Konfirmasi label, kelompok ALG dan format BPOM 2026 terlebih dahulu.');
 if(!['serving','package'].includes(basis))throw Error('Pilih basis per sajian atau per kemasan yang sesuai dengan label.');
 const r=ALG_SODIUM.find(x=>x.id===group);if(!r)throw Error('Pilih kelompok ALG pada label.');
 const value=required(mg,{max:100000});const percent=value/r.mg*100;
 return {mg:value,algMg:r.mg,percent,rounded:Math.round(percent),basis,zeroLabel:value===0};
}
const thresholds=Object.freeze({sugar:Object.freeze([0.5,6,12.5]),sodium:Object.freeze([5,120,500]),fat:Object.freeze([0.5,3,17])});
export function nutrientLevel(key,value){if(!Object.hasOwn(thresholds,key))throw Error('Zat gizi tidak dikenal.');const n=num(value,{max:key==='sodium'?100000:100});if(n===null)return null;const i=thresholds[key].findIndex(x=>n<=x);return 'ABCD'[i<0?3:i];}
export function nutriLevel({category,basis,sugar,sodium,fat,sweetener,confirmed}){
 if(confirmed!==true||basis!=='ready100ml')throw Error('Konfirmasi data per 100 mL produk siap konsumsi, gula tanpa laktosa dan komposisi pemanis.');
 if(!['drink','plainLiquid','plainPowder'].includes(category))throw Error('Kategori belum sesuai atau termasuk pengecualian. Nutri-Level tidak dihitung.');
 const plain=category!=='drink';
 const levels={sugar:nutrientLevel('sugar',sugar),sodium:nutrientLevel('sodium',sodium),fat:plain?null:nutrientLevel('fat',fat)};
 const applicable=plain?[levels.sugar,levels.sodium]:Object.values(levels);
 if(applicable.some(v=>v===null)||!['none','natural','artificial'].includes(sweetener))return {levels,plain,level:null,reason:'Data zat gizi atau pemanis belum lengkap.'};
 const candidate=applicable.sort().at(-1);
 if((candidate==='A'&&sweetener!=='none')||(candidate==='B'&&sweetener==='artificial'))return {levels,plain,level:null,reason:'Level numerik tidak memenuhi ketentuan pemanis. Jangan menentukan level lain secara otomatis; perlu telaah.'};
 return {levels,plain,level:candidate,reason:null};
}
