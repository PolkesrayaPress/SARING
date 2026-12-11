// Permenkes 28/2019, Lampiran I, Tabel 3 (pp. 12–14). mg/orang/hari.
// Reference rows, not personal targets, upper limits or label reference values.
export const AKG_SOURCE=Object.freeze({regulation:'Permenkes Nomor 28 Tahun 2019',table:3,url:'https://jdih.kemkes.go.id/documents/peraturan-menteri-kesehatan-nomor-28-tahun-2019',unit:'mg/orang/hari'});
const rows=[
['c0','Bayi/Anak','0–5 bulan',120,400,180,12],
['c6','Bayi/Anak','6–11 bulan',370,700,570,12],
['c1','Bayi/Anak','1–3 tahun',800,2600,1200,12],
['c4','Bayi/Anak','4–6 tahun',900,2700,1300,12],
['c7','Bayi/Anak','7–9 tahun',1000,3200,1500,12],
['m10','Laki-laki','10–12 tahun',1300,3900,1900,12],
['m13','Laki-laki','13–15 tahun',1500,4800,2300,12],
['m16','Laki-laki','16–18 tahun',1700,5300,2500,12],
['m19','Laki-laki','19–29 tahun',1500,4700,2250,12],
['m30','Laki-laki','30–49 tahun',1500,4700,2250,13],
['m50','Laki-laki','50–64 tahun',1300,4700,2100,13],
['m65','Laki-laki','65–80 tahun',1100,4700,1900,13],
['m80','Laki-laki','80+ tahun',1000,4700,1600,13],
['f10','Perempuan','10–12 tahun',1400,4400,2100,13],
['f13','Perempuan','13–15 tahun',1500,4800,2300,13],
['f16','Perempuan','16–18 tahun',1600,5000,2400,13],
['f19','Perempuan','19–29 tahun',1500,4700,2250,13],
['f30','Perempuan','30–49 tahun',1500,4700,2250,13],
['f50','Perempuan','50–64 tahun',1400,4700,2100,13],
['f65','Perempuan','65–80 tahun',1200,4700,1900,13],
['f80','Perempuan','80+ tahun',1000,4700,1600,13]
];
const additions=[['p1','Hamil','Trimester 1',0,0,0,13],['p2','Hamil','Trimester 2',0,0,0,13],['p3','Hamil','Trimester 3',0,0,0,13],['l1','Menyusui','6 bulan pertama',0,400,0,14],['l2','Menyusui','6 bulan kedua',0,400,0,14]];
const make=(list,kind)=>Object.freeze(list.map(([id,group,age,sodiumMg,potassiumMg,chlorideMg,page])=>Object.freeze({id,group,age,sodiumMg,potassiumMg,chlorideMg,page,kind})));
export const AKG_GROUPS=make(rows,'base');
export const AKG_ADDITIONS=make(additions,'addition');
export function akgLookup(id){return AKG_GROUPS.find(r=>r.id===id)||null;}
export function akgAddition(id){return AKG_ADDITIONS.find(r=>r.id===id)||null;}
