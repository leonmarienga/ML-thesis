const b=require('./results.json'), assert=require('node:assert/strict'),{createHash}=require('node:crypto'),{execFileSync}=require('node:child_process');
const zip='FRWOUN_20230331.zip';
const files=execFileSync('unzip',['-Z1',zip],{encoding:'utf8'}).trim().split('\n').sort();
assert.deepEqual(files,b.rows.map(r=>r.filename));
const m=h=>+h.slice(0,2)*60 + +h.slice(2);
const parsed=files.map((n,i)=>{
 const raw=execFileSync('unzip',['-p',zip,n]), lines=raw.toString().split('\n'), row=b.rows[i];
 const [z,c]=lines[3].split('-');
 assert.equal(createHash('sha256').update(raw).digest('hex'),row.sha256);
 const headline=lines[9].match(/^(\d+) PM CDT/)[1];
 const normal=String((+headline.slice(0,-2)+17)*100 + +headline.slice(-2));
 const w=lines[1].slice(-4);
 const poly=lines.join('\n').split('LAT...LON')[1].split('$$')[0].trim().split(/\s+/).map(Number);
 const points=[];for(let j=0;j<poly.length;j+=2)points.push(poly.slice(j,j+2));
 assert.deepEqual([z,c.slice(2),normal,w,points],[row.zone,row.code_expires,row.body,row.header,row.points]);
 return [z,normal,w,points];
});
assert.deepEqual(parsed.map(([,a,d])=>m(d)-m(a)),b.body_header_delta_min);
const target=parsed.filter(([z])=>z==='OKZ019');
for(const [i,c] of b.test_cutoffs.entries()){
 assert.equal(target.filter(([,a])=>a<=c).length,b.body_versions[i]);
 assert.equal(target.filter(([,a,w])=>a<=c&&w<=c).length,b.both_markers_versions[i]);
}
const areas=target.map((x)=>{const [base,...p]=x[3];let t=0;
 for(let i=1;i<p.length;i++)t+=(p[i-1][0]-base[0])*(p[i][1]-base[1])-(p[i-1][1]-base[1])*(p[i][0]-base[0]);
 return Math.abs(t);
});
assert.deepEqual(areas,b.old_and_new_shoelace_twice_area_grid_units);
assert.equal(target[0][3].filter(p=>target[1][3].some(q=>String(p)===String(q))).length,b.shared_vertices);
assert(b.authenticated_receipt_versions.every(n=>n===0));
console.log('four ZIP member hashes, distinct line clocks, six cutoffs and both polygon areas independently checked');
