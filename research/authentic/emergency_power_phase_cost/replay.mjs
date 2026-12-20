const rates = [["II",317000,1524000],["III",298900,1024300],["IV",100250,502100],["II+III_if_concurrent",615900,2548300]];
const boundary=10000000;
function compute(){
  return rates.map(([type,daily,early])=>{
    const cases=Array.from({length:147},(_,i)=>i+4).map(days=>[days,days*daily,days*daily+early,(days-4)*daily+early]);
    const firsts=[1,2,3].map(k=>cases.find(x=>x[k]>=boundary)[0]);
    const equation=[0,early,early-4*daily].map(add=>Math.max(4,Math.ceil((boundary-add)/daily)));
    if(JSON.stringify(firsts)!==JSON.stringify(equation))throw Error(type);
    const ambiguous=cases.filter(([,a,b,c])=>Math.min(a,b,c)<boundary&&Math.max(a,b,c)>=boundary).map(x=>x[0]);
    if(ambiguous.length!==Math.max(...equation)-Math.min(...equation))throw Error(type);
    return {type,first_boundary_days:equation,ambiguous_days:ambiguous,day_13:cases[9].slice(1),day_31:cases[27].slice(1)};
  });
}
console.log(JSON.stringify(compute(),null,2));
