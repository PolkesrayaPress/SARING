import {dataset} from './core.js';
export const CATALOG_VERSION='2026-12-05.2';
export const CATALOG_FILES=Object.freeze([
  {
    "path": "./assets/foods.json",
    "count": 33,
    "sha256": "c9c1772346696d5b0f6dfde95e24370086dcdb58fab999905c8e01653f23d5f8"
  },
  {
    "path": "./assets/datasets/cnf2026-01.json",
    "count": 2186,
    "sha256": "e2f7268508574c07e52c480e1a3e2af4ad4a9aa633b1024fcf2c5f584974a722"
  },
  {
    "path": "./assets/datasets/cnf2026-02.json",
    "count": 2144,
    "sha256": "97899393092df1241160cf6bfec502f26003500364f816750b0d192c2d4931a1"
  },
  {
    "path": "./assets/datasets/cnf2026-03.json",
    "count": 1663,
    "sha256": "6ff8242f8a2a6225c262d29097d2dae28fd9d1614077ba15998ac34ed984af7a"
  },
  {
    "path": "./assets/datasets/usda-foundation2026-01.json",
    "count": 424,
    "sha256": "cfe4e7eb115d04d99eb7eaaaa55c201953f3a22e242c01cc9b1b21db2c1fa50a"
  },
  {
    "path": "./assets/datasets/fda-previous-01.json",
    "count": 41,
    "sha256": "fec3acb8e9b55243ac227a8061e788d73bfe7f3d88013505303c096093bb3b08"
  },
  {
    "path": "./assets/datasets/tkpi2020-review.json",
    "count": 1066,
    "sha256": "e0d58857a971e0080387b0e981c69baef1fa5cc1a52b078c4578a4f3585804af"
  },
  {
    "path": "./assets/datasets/nutrisurvey-review.json",
    "count": 1105,
    "sha256": "1d430b3487baf60e0c307424972c0d413ab010d9202fad1613e6e808ea435255"
  },
  {
    "path": "./assets/datasets/andrafarm-review.json",
    "count": 1148,
    "sha256": "b509ec468f80b86874c813d8750ce01ebf6cc28c2eff1052130f6cc66a0d3230"
  }
].map(Object.freeze));
export const CATALOG_COUNT=CATALOG_FILES.reduce((n,f)=>n+f.count,0);
async function readPart(part,fetcher){const response=await fetcher(part.path);if(!response.ok)throw Error(part.path+': HTTP '+response.status);const records=dataset(await response.json());if(records.length!==part.count)throw Error(part.path+': jumlah record tidak sesuai versi');return records;}
// All extension parts are committed together; the original 33 are a fallback only.
export async function loadCatalog(fetcher=fetch){
 let base=[];try{base=await readPart(CATALOG_FILES[0],fetcher);}catch(e){return {records:[],complete:false,error:'Database dasar gagal: '+e.message};}
 try{const chunks=await Promise.all(CATALOG_FILES.slice(1).map(f=>readPart(f,fetcher)));return {records:dataset([...base,...chunks.flat()]),complete:true,error:null};}
 catch(e){return {records:base,complete:false,error:'Database terintegrasi belum lengkap. Hanya referensi dasar tersedia. Periksa koneksi dan muat ulang. '+e.message};}
}
// Retain old imports in IndexedDB/backup. Bundled IDs win for lookup; never delete user data on upgrade.
export function mergeCatalog(builtIn,local){const ids=new Set(builtIn.map(r=>r.id));return [...builtIn,...local.filter(r=>!ids.has(r.id))];}
export function overlappingCount(builtIn,local){const ids=new Set(builtIn.map(r=>r.id));return local.filter(r=>ids.has(r.id)).length;}
