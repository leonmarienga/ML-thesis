const rows=[
 ['2007-10-24','3279EM','05','MASF',5000000],
 ['2007-10-26','3279EM','05-01','MASF',-5000000],
 ['2007-10-27','1731DR','07','MASF',22500000],
 ['2007-10-28','1731DR','07-01','MASF',-22500000],
 ['2007-10-28','1731DR','08','MASF',22500000],
 ['2007-10-28','1731DR','08-01','MASF',-22500000],
 ['2007-11-19','1731DR','08-02','MASF',20000000],
 ['2007-11-19','1731DR','11','MASF',20000000],
 ['2007-10-24','3279EM','03','MERS',40000000],
 ['2007-10-24','3279EM','03-01','MERS',-40000000],
 ['2007-12-04','3279EM','03-02','MERS',4565320]
];
const bills=[16819800,19543200];
const totals={};
for(const [d,p,id,f,c] of rows){
 const k=f+'/'+p;
 const val=totals[k]??(totals[k]=[0,0,0]);
 val[c<0?1:0]+=c;val[2]+=c;
}
const running=new Map();
for(const [d,p,id,f,c] of rows){
 const k=f+'/'+p;
 const byDay=running.get(k)??new Map();
 byDay.set(d,(byDay.get(d)??0)+c);
 running.set(k,byDay);
}
for(const [k,d] of running){
 let n=0;
 for(const [day,c] of [...d.entries()].sort(([a],[b])=>a.localeCompare(b)))n+=c;
 if(n!==totals[k][0]+totals[k][1]||n!==totals[k][2])throw Error(k);
}
const bill=bills.reduce((a,b)=>a+b,0);
const comparison=[bill,bill-5000000,totals['MASF/1731DR'][2]-bill];
if(JSON.stringify(totals)!=='{"MASF/3279EM":[5000000,-5000000,0],"MASF/1731DR":[85000000,-45000000,40000000],"MERS/3279EM":[44565320,-40000000,4565320]}'||comparison.join()!=='36363000,31363000,3637000')throw Error('totals');
console.log(JSON.stringify({columns:['reported_receipt_day','prefix','suffix','scope','appendix_cost_cents'],rows,totals,comparison},null,2));
