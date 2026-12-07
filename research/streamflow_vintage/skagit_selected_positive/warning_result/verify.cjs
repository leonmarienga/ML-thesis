// Independently scan preserved IEM ZIPs and reproduce the admission roster.
'use strict';
const fs=require('node:fs'), {inflateRawSync}=require('node:zlib'), assert=require('node:assert/strict');
const crypto=require('node:crypto'), path=require('node:path');
const root=process.argv[2], index=JSON.parse(fs.readFileSync(path.join(root,'INDEX.json'))),
      received=JSON.parse(fs.readFileSync(process.argv[3]));
const idset=new Set(), actual=new Map(), eventKeys=new Set(), slots=new Set(), notCaptured=[];
let trailing=0;
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const epoch=x=>Date.UTC(+x.slice(0,4),+x.slice(4,6)-1,+x.slice(6,8),+x.slice(8,10),+(x.slice(10,12)||0));
const rootDays=new Set(index.filter(x=>x.parent===null).map(x=>x.partition));
assert.equal(rootDays.size,20);
for(let day=11;day<21;day++) for(const k of ['FLWSEW','FLSSEW']) assert(rootDays.has(k+'_202111'+day+'00_202111'+(day+1)+'00'));
// Central-directory offsets distinguish entries with identical filenames.
function members(buf) {
  const e=buf.lastIndexOf(Buffer.from([0x50,0x4b,0x05,0x06]));
  assert(e>=0 && e+22+buf.readUInt16LE(e+20)===buf.length);
  assert.equal(buf.readUInt16LE(e+4),0);assert.equal(buf.readUInt16LE(e+6),0);
  const count=buf.readUInt16LE(e+10), directory=buf.readUInt32LE(e+16);
  assert.equal(buf.readUInt16LE(e+8),count);
  let j=directory;const out=[];
  for(let i=0;i<count;i++){
    assert.equal(buf.readUInt32LE(j),0x02014b50);
    const method=buf.readUInt16LE(j+10), compressed=buf.readUInt32LE(j+20), size=buf.readUInt32LE(j+24);
    const l=buf.readUInt16LE(j+28), x=buf.readUInt16LE(j+30), c=buf.readUInt16LE(j+32);
    const k=buf.readUInt32LE(j+42);
    assert.equal(buf.readUInt32LE(k),0x04034b50);
    const from=k+30+buf.readUInt16LE(k+26)+buf.readUInt16LE(k+28);
    const raw=buf.subarray(from,from+compressed);
    assert([0,8].includes(method));
    const b=method===0?raw:inflateRawSync(raw,{maxOutputLength:1000000});
    assert.equal(b.length,size);
    const name=buf.subarray(j+46,j+46+l).toString('ascii');
    assert.equal(buf.subarray(k+30,k+30+buf.readUInt16LE(k+26)).toString('ascii'),name);
    out.push({name,data:b});j+=46+l+x+c;
  }
  assert.equal(j,directory+buf.readUInt32LE(e+12));return out;
}
for(const item of index){
  const {partition,status}=item, [pil,a,b]=partition.split('_'), lo=epoch(a), hi=epoch(b);
  const f=ext=>path.join(root,partition+'.'+ext);
  for(const ext of ['body','headers']) assert.equal(fs.existsSync(f(ext))?hash(fs.readFileSync(f(ext))):null,item[ext+'_sha256']);
  if(status==='invalid'||status==='capped'&&item.parent){ notCaptured.push(partition); continue; }
  assert(fs.readFileSync(f('headers'),'ascii').trim().match(/HTTP\/[^ ]+ 200(\s|$)/));
  const body=fs.readFileSync(f('body'));
  const entries=members(body);
  assert.equal(entries.length,item.members);
  if(status==='capped') { assert(entries.length>=100); continue; }
  assert(entries.length<100);
  for(let i=lo;i<hi;i+=3600000){const k=pil+i;assert(!slots.has(k));slots.add(k);}
  for(const {name,data} of entries){
    assert(new RegExp('^'+pil+'_[0-9]{12}\\.txt$').test(name));
    const stamp=name.slice(7,19), ms=epoch(stamp);
    assert(ms>=lo&&ms<=hi);
    if(ms===hi){trailing++;continue;}
    const lines=data.toString('latin1').split(/\r?\n/);
    const id=name+':'+hash(data); idset.add(id);
    const header=lines.some(line=>/^WGUS[0-9]{2}$/.test(line.split(/\s+/)[0]) && line.split(/\s+/)[1]==='KSEW' && line.split(/\s+/)[2]===stamp.slice(6,12));
    data.toString('latin1').split('$$').forEach((s,i)=>{
      const h=[], p=[];let hCount=0;
      for(const line of s.split(/\r?\n/)){
        const fields=line.split('.');
        if(fields[0]==='/MVEW1') h.push(line);
        if(/^\/[A-Z0-9]{5}$/.test(fields[0]) && /^[0-9NU]$/.test(fields[1]||'') && fields.length>2) hCount++;
        if(fields[0]==='/O'&&/^[A-Z]{3}$/.test(fields[1]||'')&&fields[2]==='KSEW'&&fields[3]==='FL'&&/^[A-Z]$/.test(fields[4]||'')&&/^\d{4}$/.test(fields[5]||''))
          p.push([fields[1],fields[4],fields[5]]);
      }
      if(!h.length) return;
      const years=new Set(h.flatMap(l=>l.split('.').slice(3,6)).filter(x=>/^\d{6}T\d{4}Z$/.test(x)).map(x=>x.slice(0,2)).filter(x=>x!=='00'));
      let key=null;
      if(h.length===1&&hCount===1&&p.length===1&&header&&years.size===1&&years.has('21')&&['W','Y'].includes(p[0][1])) {
        key=['2021','KSEW','FL',p[0][1],p[0][2]].join('-');eventKeys.add(key);
      }
      const rec={source_id:id,archive_utc:new Date(ms).toISOString().replace('.000Z','Z'),segment:i,
                 header_agrees:header,p,h,other_h_count:hCount-h.length,event_key:key};
      actual.set(id+':'+i,rec);
    });
  }
}
assert.equal(received.stage_read,false);assert.equal(received.public_receipt_established,false);
assert.equal(received.planned_product_hours,480);
assert.equal(received.captured_product_hours,slots.size);
assert.equal(received.distinct_office_member_ids,idset.size);
assert.equal(received.trailing_boundary_exclusions,trailing);
assert.deepEqual(received.uncovered,notCaptured.sort());
assert.deepEqual(received.dated_event_keys,[...eventKeys].sort());
assert.equal(received.candidates.length,actual.size);
for(const e of received.candidates)assert.deepEqual(e,actual.get(e.source_id+':'+e.segment));
console.log(JSON.stringify({partitions:index.length,covered_product_hours:slots.size,
    office_member_ids:idset.size,gauge_segments:actual.size,event_keys:[...eventKeys].sort(),passed:true}));
