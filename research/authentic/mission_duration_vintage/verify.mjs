const rows=[["2017-09-27","2017-09-27","2017-10-30"],["2017-10-20","2017-09-27","2018-03-31"],["2018-01-10","2017-09-27","2018-03-19"],["2018-02-06",null,null],["2018-03-01","2017-09-27","2018-04-18"],["2018-03-20","2017-09-27","2018-05-18"],["2018-05-10","2017-09-27","2018-06-17"]];
const D=86400000;
const ms=s=>Date.parse(s+"T00:00:00Z");
const elapsed=(a,b)=>(ms(b)-ms(a))/D;
const result=rows.map(([action,start,end])=>({action,start,end,day_difference:start===null?null:elapsed(start,end)}));
const select=(day,publish)=>result.filter(r=>(publish??r.action)<day).at(-1)??null;
const cuts=["2017-09-23","2017-09-24","2017-09-28","2017-10-21","2018-01-11","2018-02-07","2018-05-11"];
const replay=cuts.map(day=>({start_of_day_cutoff:day,latest_documented_action:select(day)?.action??null,action_date_only_duration:select(day)?.day_difference??null,gao_publication_only_duration:select(day,"2019-04-24")?.day_difference??null}));
console.log(JSON.stringify({result,replay},null,2));
