/* SARING adapter to the documented santap-label-2 extraction contract.
   Not a clinical engine. Reject unsupported bases and inconsistent read status. */
import {aiRecord,num} from './core.js';
const readStates=new Set(['terbaca','tidak_terbaca','tidak_terlihat','tidak_relevan']);
const bases={per_sajian:'serving',per_100g:'100g',per_100ml:'100ml'};
export function adaptSantap(d,requestedMode){
 if(!d||d.versi!=='santap-label-2'||!d.status||typeof d.status!=='object'||Array.isArray(d.status))throw Error('Kontrak SANTAP v2 tidak valid');
 const st=k=>{const v=d.status[k];if(!readStates.has(v))throw Error('Status bacaan wajib: '+k);return v};
 function read(k,value){let s=st(k);if(s==='terbaca'){if(value===null||value===undefined||value==='')throw Error('Status terbaca tetapi nilai kosong: '+k);return value}if(value!==null&&value!==undefined&&value!=='')throw Error('Nilai tanpa status terbaca: '+k);return null}
 const name=read('nama_produk',d.nama_produk);if(!name)throw Error('Nama produk belum terbaca; masukkan manual setelah konfirmasi');
 if(!['minuman_siap_minum','minuman_bubuk_konsentrat','pangan_padat','pangan_lain'].includes(d.jenis))throw Error('Jenis produk belum jelas; periksa manual');
 const mode=requestedMode===5?5:d.jenis.startsWith('minuman_')?2:1;
 if(d.basis==='per_kemasan')throw Error('Basis per kemasan belum didukung oleh SARING. Masukkan manual sesuai label dan jumlah sajian yang diketahui; jangan anggap per sajian.');
 if(d.basis!==null&&d.basis!==undefined&&!Object.hasOwn(bases,d.basis))throw Error('Basis SANTAP tidak dikenal');
 const basis=bases[d.basis]||null;
 if(!d.inti||typeof d.inti!=='object'||Array.isArray(d.inti))throw Error('Objek inti wajib');
 const fields={sodium_mg:'natrium_mg',energy_kcal:'energi_kkal',protein_g:'protein_g',fat_g:'lemak_total_g',carbohydrate_g:'karbohidrat_total_g',sugar_g:'gula_g'};
 let nutrition={};for(const [k,v] of Object.entries(fields))nutrition[k]=read(v,d.inti[v]);
 if(Object.values(nutrition).some(v=>v!==null)&&(!basis||st('tabel_gizi')!=='terbaca'))throw Error('Basis/status tabel gizi belum terkonfirmasi');
 const salt=read('garam_g',d.inti.garam_g);if(salt!==null)num(salt,{max:100000}); // Do not infer sodium or double count salt.
 const comp=read('komposisi',d.komposisi);if(comp!==null&&(typeof comp!=='string'||comp.length>4000))throw Error('Komposisi tidak valid atau terlalu panjang');
 const portion=read('takaran_saji',d.takaran_saji);if(portion!==null&&!['g','ml','mL'].includes(d.satuan_takaran))throw Error('Satuan takaran belum diketahui');
 const ml=read('volume_saji_ml',d.volume_saji_ml);
 if(ml!==null&&portion!==null&&['ml','mL'].includes(d.satuan_takaran)&&num(ml)!==num(portion))throw Error('Volume saji berbeda dengan takaran');
 // SANTAP v2 does not define a dedicated read status for servings_per_package: do not import that value silently.
 const canonical=aiRecord({schema_version:'1.0',mode,name,basis,ingredients:[],nutrition,serving_size_g:d.satuan_takaran==='g'?portion:null,serving_size_ml:ml??(['ml','mL'].includes(d.satuan_takaran)?portion:null),servings_per_package:null});
 return {...canonical,rawComposition:comp||'',warnings:[...(salt!==null&&nutrition.sodium_mg===null?['Label hanya garam atau natrium belum terbaca; natrium tetap kosong.']:[]),...(d.sajian_per_kemasan!==null&&d.sajian_per_kemasan!==undefined?['Jumlah sajian per kemasan perlu dikonfirmasi manual: '+String(d.sajian_per_kemasan).slice(0,40)]:[])]};
}
