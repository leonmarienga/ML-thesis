// Fictional runoff depths in arbitrary integer units. No historical observations.
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>i+a);
const grid=range(1,5).flatMap(f=>[1,2].map(k=>[f,k]));
const q=([f,k],p)=>k*Math.max(p-f,0);
const src=[2,2];
const train=[[2,4],[4,6]];
const test=[1,3,5,7,9,11];
const sse=(prediction,actual,pts)=>pts.map(p=>prediction(p)-actual(p)).reduce((s,e)=>s+e*e,0);
const mae=(prediction,actual)=>test.reduce((s,p)=>s+Math.abs(prediction(p)-actual(p)),0);
const rows=[];
for(const [f,k] of grid) for(const bypass of [0,2]) for(const pts of train){
 const y=p=>q([f,k],p)+bypass*Math.max(p-6,0);
 const [a,b]=pts, ya=y(a),yb=y(b);
 const linear=p=>Math.max(0,ya+(yb-ya)*(p-a)/(b-a));
 const prof=grid.map(m=>[m,sse(p=>q(m,p),y,pts),(m[0]-src[0])**2+(m[1]-src[1])**2]);
 const choices=Array.from({length:2},(_,w)=>[...prof].sort((a,b)=>(a[1]+w*a[2])-(b[1]+w*b[2]))[0][0]);
 // Verify grid fit using an explicit score threshold and fixed ascending grid order.
 for(const w of [0,1]){
   const z=prof.map(r=>r[1]+w*r[2]);
   const first=z.findIndex(v=>z.every(u=>u>=v));
   if(grid[first]!==choices[w])throw Error('choice mismatch');
 }
 const models=[linear,p=>q(src,p),...choices.map(m=>p=>q(m,p))];
 const errors=models.map(m=>mae(m,y));
 if(errors.some(e=>!Number.isFinite(e)||e<0))throw Error('bad result');
 rows.push({f,k,bypass,train:pts,choices,errors});
}
const summary=[0,2].flatMap(bypass=>train.map(pts=>{
 const s=rows.filter(r=>r.bypass===bypass&&r.train===pts);
 const totals=[0,1,2,3].map(i=>s.reduce((v,r)=>v+r.errors[i],0));
 return {bypass,train:pts,n:s.length,totals,priorWins:s.filter(r=>r.errors[3]<r.errors[2]).length,priorLosses:s.filter(r=>r.errors[3]>r.errors[2]).length};
}));
if(rows.length!==40||summary.some(s=>s.n!==10))throw Error('coverage');
const observed=summary.map(s=>s.totals);
if(JSON.stringify(observed)!=='[[109.5,211,47,54],[15,211,10,28],[289.5,157,221,210],[195,157,190,196]]')throw Error('summary');
console.log(JSON.stringify({order:['two-point line','fixed source','target-only physics','source-prior physics'],test,rows,summary},null,2));
