const assert = require("node:assert/strict"), fs = require("node:fs"), vm = require("node:vm");
const [base, built] = process.argv.slice(2).map(p => fs.readFileSync(p, "utf8"));
const htmlPath = require("node:path").join(__dirname, "i40-panel.html");
const jsPath = require("node:path").join(__dirname, "i40-panel.js");
const patched = built.replace('<a href="#i40-case">I-40 vehicle eligibility</a>\n',"")
    .replace(fs.readFileSync(htmlPath,"utf8"),"")
    .replace("<script>"+fs.readFileSync(jsPath,"utf8")+"</script>\n","");
assert.equal(patched,base,"Existing viewer, scripts and embedded data must be byte-identical");
const elements = new Map();
const handle = new Map();
const cases = { initial: {standard:"Blocked",wide:"Blocked",unknown:"Blocked"},
    restricted: {standard:"Eligible",wide:"Blocked",unknown:"Not authorized"},
    reclosed: {standard:"Blocked",wide:"Blocked",unknown:"Blocked"},
    unknown: {standard:"Not authorized",wide:"Not authorized",unknown:"Not authorized"} };
const controls = ["i40-phase","i40-load","i40-dir"];
for (const [i,id] of [...controls,"i40-result","i40-detail"].entries()) {
  assert.equal(built.split('id="'+id+'"').length,2);
  elements.set(id,{value:["initial","standard","east"][i],textContent:"",
    addEventListener(event, fn) { assert.equal(event,"change"); handle.set(id,fn); }});
}
vm.runInNewContext(built.match(/<script>(\(function \(\) \{\n  "use strict";\n  const snapshots[\s\S]*?)<\/script>/)[1],{
  document:{getElementById:id=>elements.get(id)}
});
assert.equal(handle.size,3);
assert.match(elements.get("i40-result").textContent,/^Blocked/);
function select(phase,load,dir) {
  [phase,load,dir].forEach((v,i)=>{elements.get(controls[i]).value=v;handle.get(controls[i])();});
  return elements.get("i40-result").textContent;
}
let executed = 0;
for (const phase of Object.keys(cases)) for (const load of Object.keys(cases[phase]))
  for (const dir of ["east","west"]) {
    assert(select(phase,load,dir).startsWith(cases[phase][load])); executed++;
  }
assert.match(select("restricted","standard","unknown"),/^Not authorized/);
assert.match(select("__proto__","standard","east"),/^Not authorized/);
assert.match(select("restricted","__proto__","east"),/^Not authorized/);
assert.match(built,/<p id="i40-result" role="status">/);
assert.equal((built.match(/<label for="i40-/g) || []).length,3);
console.log(JSON.stringify({fixture_rows:executed,guard_checks:3,original_viewer_byte_exact:true,engine:"Node DOM adapter; not a browser or accessibility certification"}));
