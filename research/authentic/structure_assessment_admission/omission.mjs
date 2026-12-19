const build=()=>{
 const out={pairs:0,reversals:0,certified:0,inconclusive:0,witness:null};
 const n=20;
 for(let ma=0;ma<=8;ma++)for(let aa=0;aa<=12;aa++)
 for(let mb=0;mb<=5;mb++)for(let ab=0;ab<=15;ab++){
 if(ma+aa>8||mb+ab>8)continue;
 const a=8-ma,b=5-mb,na=n-ma-aa,nb=n-mb-ab;
 const la=a,ua=a+ma+aa,lb=b,ub=b+mb+ab;
 if(!(la<=8&&8<=ua&&lb<=5&&5<=ub))throw Error("invalid bound");
 out.pairs++;
 if(a*nb<b*na){out.reversals++; out.witness??={a,na,b,nb,ma,aa,mb,ab};}
 if(la>ub)out.certified++;else out.inconclusive++;
 if(lb>ua)throw Error("false certificate");
 if(a*nb<b*na&&la>ub)throw Error("reversal with certificate");
 }
 return out;
};
const o=build();
const options=k=>{const a=[];for(let m=0;m<=8;m++)for(let s=0;s<=20-m;s++)if(s<=k&&k<=s+m&&20-m-s<=20-k)a.push({s,m});return a;};
const a=options(8), b=options(5);let r=0,v=0;
for(const x of a)for(const y of b){r+=x.s/(20-x.m)<y.s/(20-y.m);v+=x.s>y.s+y.m;}
if(a.length*b.length!==o.pairs||r!==o.reversals||v!==o.certified||o.pairs!==1755||r!==307||v!==300)throw Error('Mismatch');
console.log(JSON.stringify(o,null,2));
