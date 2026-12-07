/* Separate display-only metadata: no numeric nutrition or state mutation. */
export const ATLAS_MANIFEST='./assets/food-atlas/manifest.json';
export const ATLAS_RIGHTS=['pending','permitted','open','private'];
const validText=(s,n)=>typeof s==='string'&&s.trim().length>0&&s.length<=n;
export function validateAtlas(rows,foods,recipes){
 if(!Array.isArray(rows)||rows.length>160)throw Error('Daftar foto tidak sesuai');
 const kinds=new Map([...foods.map(r=>[r.id,'food']),...recipes.map(r=>[r.id,'recipe'])]),seen=new Set();
 for(const r of rows){if(!r||!kinds.has(r.record_id)||seen.has(r.record_id)||r.kind!==kinds.get(r.record_id)||r.path!==`assets/food-atlas/${r.record_id}.webp`||!/^dayak-(?:recipe-)?(?:2025|2026)-[a-z0-9-]+$/.test(r.record_id)||!ATLAS_RIGHTS.includes(r.rights)||!validText(r.credit,250)||!validText(r.source,350)||!validText(r.ref,350)||!/^[a-f0-9]{64}$/.test(r.sha256))throw Error('Metadata foto tidak sesuai');seen.add(r.record_id);}
 return rows;
}
export async function loadAtlas(foods,recipes,fetcher=fetch){const r=await fetcher(ATLAS_MANIFEST);if(!r.ok)throw Error('Daftar foto belum tersedia');return validateAtlas(await r.json(),foods,recipes);}
export function atlasMatches(filename,rows){const stem=filename.split(/[\\/]/).pop().replace(/\.[^.]+$/,'');const normal=s=>s.normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();const x=normal(stem);return rows.filter(r=>x===normal(r.id)||[r.name,...(r.aliases||[])].some(n=>x===normal(n)));}
export function mergeAtlas(old,updates,foods,recipes){validateAtlas(old,foods,recipes);validateAtlas(updates,foods,recipes);const m=new Map(old.map(r=>[r.record_id,r]));for(const r of updates)m.set(r.record_id,r);return validateAtlas([...m.values()],foods,recipes);}
