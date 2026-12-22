// All inputs in dollars, retaining the city's approximate source precision.
const costs=[82000000,3000000,9000000], shares=[90,75,75];
const exact=sum=>costs.reduce(sum,0);
const city=exact((a,b)=>a+b);
const conditional=exact((a,b,i)=>a+b*shares[i]/100);
const byRate=82000000*9/10+(3000000+9000000)*3/4;
if(city!==94000000 || conditional!==82800000 || byRate!==conditional) throw Error('mismatch');
console.log(JSON.stringify({city_parts:costs, city_nominal_total:city, exact_rates_if_applied_percent:shares, conditional_arithmetic_not_obligation:conditional, usable_target:null},null,2));
