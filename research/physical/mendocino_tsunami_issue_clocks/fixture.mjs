const messages=[
  [1,'18:49:53','18:51:15','warning','7.3'],
  [2,'19:24:52','19:25:54','warning','7.0'],
  [3,'19:54:32','19:55:23','cancelled','7.0'],
];
const sites=[['Mattole River','18:50:00'],['Cape Mendocino','18:55:00'],['DART 46411','19:05:00'],['Eureka','19:10:00'],['Arena Cove','19:20:00'],['Crescent City','19:20:00']];
const cutoffs=['18:50:00','19:25:00','19:55:00'];
const secs=t=>t.split(':').reduce((s,n)=>60*s+Number(n),0);
const diff=(a,b)=>{
  const d=secs(a)-secs(b), iso=t=>Date.parse('2024-12-05T'+t+'Z');
  if((iso(a)-iso(b))/1000!==d)throw Error('arithmetic mismatch');
  return d;
};
const current=(t,k)=>messages.filter(m=>diff(t,m[k])>=0).at(-1)?.[0]??null;
const out={
  gaps:messages.map(([n,a,b])=>[n,diff(b,a)]),
  known:cutoffs.map(t=>[t,current(t,1),current(t,2)]),
  forecastOffsets:sites.map(([name,t])=>[name,t,diff(t,messages[0][1]),diff(t,messages[0][2])])
};
if(JSON.stringify(out.gaps)!=='[[1,82],[2,62],[3,51]]'||JSON.stringify(out.known.map(x=>x.slice(1)))!=='[[1,null],[2,1],[3,2]]'||out.forecastOffsets[0][2]!==7||out.forecastOffsets[0][3]!==-75)throw Error('fixture mismatch');
console.log(JSON.stringify(out,null,2));
