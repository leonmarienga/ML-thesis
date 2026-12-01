"use strict";
const assert = require("node:assert/strict"), fs = require("node:fs"), vm = require("node:vm");
const html = fs.readFileSync(process.argv[2],"utf8");
class Element {
  constructor() { this.children=[]; this.attrs={}; this.handlers={}; this.text=""; this.hidden=false; this.disabled=false; }
  get textContent(){ return this.text + this.children.map(c=>c.textContent).join("\n"); }
  set textContent(value){ this.text=value; this.children=[]; }
  setAttribute(key,value){ this.attrs[key]=value; }
  appendChild(node){ this.children.push(node); }
  replaceChildren(){ this.text=""; this.children=[]; }
  addEventListener(kind,fn){ this.handlers[kind]=fn; }
  fire(kind){ this.handlers[kind](); }
}
const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(ids.length,new Set(ids).size);
const elements = Object.fromEntries(ids.map(id=>[id,new Element()]));
const e = id => elements[id];
e("arm").value = "assisted";
e("embedded-traces").text = html.match(/<script id="embedded-traces" type="application\/json">([^<]+)<\/script>/)[1];
const script = html.match(/<script>\s*([^]*?)<\/script>/)[1];
vm.runInNewContext(script,{document:{createElement:()=>new Element(),getElementById:e}});
const next = () => e("advance").fire("click");
const select = value => {e("arm").value=value;e("arm").fire("change");};
const toggle = () => e("audit-toggle").fire("click");
const t = () => e("timeline").textContent;
assert.match(t(), /Fixed evidence and cutoff/);
assert.doesNotMatch(t(), /Optimizer recommendation|Scripted initial commitment|Selected dispatch/);
assert(e("audit-toggle").hidden);
next();
assert.match(t(), /Scripted initial commitment/);
assert.doesNotMatch(t(), /Optimizer recommendation|Scripted override reason|Selected dispatch/);
next();
assert.match(t(), /Optimizer recommendation/);
assert.doesNotMatch(t(), /Scripted override reason|Selected dispatch/);
next();
assert.match(t(), /Scripted override reason/);
assert.doesNotMatch(t(), /Selected dispatch/);
next();
assert.match(t(), /Selected dispatch \(simulated only\)/);
assert.match(t(), /Minimum coverage: 0 • Weighted service units delivered: 5/);
assert(e("advance").disabled && !e("audit-toggle").hidden && e("audit").hidden);
toggle();
assert.match(e("audit").textContent,/after cutoff/);
assert.equal(e("audit-toggle").attrs["aria-expanded"],"true");
select("unaided");
assert(e("audit").hidden && e("audit-toggle").hidden && !e("advance").disabled && !e("audit").textContent);
next();
assert.doesNotMatch(t(), /Optimizer recommendation|Scripted override reason|Scripted initial commitment/);
assert.match(t(), /Weighted service units delivered: 9\/2/);
select("automated");
assert.doesNotMatch(t(), /Optimizer recommendation|Selected dispatch/);
next();next();
assert.match(t(), /Optimizer recommendation/);
assert.doesNotMatch(t(), /Scripted override reason|Scripted initial commitment/);
assert.match(t(), /Weighted service units delivered: 21\/4/);
e("reset").fire("click");
assert.doesNotMatch(t(), /Optimizer recommendation|Selected dispatch/);
assert.match(e("status").textContent, /Phase 1 of 3/);
assert(!/<script[^>]+\bsrc=/i.test(html) && !/<form\b/i.test(html));
console.log("PASS: all three arms, phases, reset, hidden audit and arm switch on generated HTML (test DOM)");
