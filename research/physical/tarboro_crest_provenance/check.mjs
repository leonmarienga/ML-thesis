// EDT as documented for the approximate Floyd crest. No live receipt times.
const rows=[[15,14,9,2600,2600],[16,9,40,3300,3400],[16,22,4,3400,3400],[17,20,0,3800,3800]];
const crest=4150;
const abs=rows.map(([d,h,m,lo,hi])=>{
 const lead=(19-d)*1440+(15-h)*60-m,
       asDate=(Date.parse('1999-09-19T15:00:00-04:00')-Date.UTC(1999,8,d,h+4,m))/60000;
 if(lead!==asDate)throw Error('clocks');
 return {issueDay:d,hour:h,minute:m,forecastFt:[lo/100,hi/100],leadMinutes:lead,errorFt:[(lo-crest)/100,(hi-crest)/100]};
});
const records={floydPeakCfs:70600,floydHighestDailyMeanCfs:70500,matthewTableCfs:41700,matthewNarrativeCfs:42500,matthewStageFt:36.29,matthewElevationFtNavd88:45.61,currentSiteAltitudeFtNavd88:9.2};
if(abs.map(r=>r.leadMinutes).join()!=='5811,4640,3896,2580'||abs.map(r=>r.errorFt[0]).join()!=='-15.5,-8.5,-7.5,-3.5')throw Error('forecast row');
console.log(JSON.stringify({rows:abs,records,dailyVsPeakCfs:70600-70500,reportFlowDisagreementCfs:42500-41700,impliedOffsetFt:(4561-3629)/100},null,2));
