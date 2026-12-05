/* SARING alpha12: deterministic, no image inference or diagnosis. */
import {num,total,LIMIT,diaryRecord} from './core.js';
export function decision(previous,planned,complete=false){
 const p=num(previous),n=num(planned),sum=total([p,n]);
 const knownTotal=sum.total;const eligible=complete===true&&knownTotal!==null;
 return {known:sum.known,total:eligible?knownTotal:null,missing:sum.missing,complete:eligible,remaining:eligible?Math.max(0,LIMIT-knownTotal):null,atOrAbove:sum.known>=LIMIT,half:n===null?null:n/2,quarter:n===null?null:n*.75};
}
export function confirmedDraft({name,date,sodium_mg,source,confirmed}){if(confirmed!==true)throw Error('Periksa dan konfirmasi hasil dahulu.');return diaryRecord({name,date,sodium_mg,source});}
// Extract suggestions only from explicit unambiguous text, no guessed basis.
export function labelHints(text){const s=String(text).slice(0,20000);function unique(re){let a=[...s.matchAll(re)].map(m=>Number(m[1].replace(',','.'))).filter(n=>Number.isFinite(n)&&n>0&&n<=10000);return new Set(a).size===1?a[0]:null;}return {grams:unique(/(?:takaran\s+saji|serving\s+size)\s*[:=]?\s*(\d+(?:[.,]\d{1,2})?)\s*g\b/gi),ml:unique(/(?:takaran\s+saji|serving\s+size)\s*[:=]?\s*(\d+(?:[.,]\d{1,2})?)\s*ml\b/gi),pack:unique(/(?:jumlah\s+sajian\s+per\s+kemasan|servings\s+per\s+container)\s*[:=]?\s*(\d+(?:[.,]\d{1,2})?)\b(?![.,]\d)/gi)};}
