import {strict as a} from 'node:assert';
import fs from 'node:fs';
const read=p=>JSON.parse(fs.readFileSync(new URL(p,import.meta.url)));
const s=read('./EVIDENCE.json'),r=read('./RESULTS.json');
const {declaration_context:d,hud:h,drf:f,jefferson_pa:p}=s;
const absolute=t=>Number(t.replace(/[^\d]/g,''));
const day=(b,c)=>(Date.parse(c)-Date.parse(b))/864e5;
a.equal(day(d.emergency_effective,d.major_effective),1);
a.equal(day(d.major_effective,d.major_notice),40);
a.equal(day(d.major_effective,h.artifact_date),173);
a.equal(f.fiscal_horizon,'FY2018');
a.deepEqual(f.alabama_print,['(705)','(704)']);
a.deepEqual(f.alabama_current_year_display,['-','-']);
const areas=Object.entries(f.portfolio_appendix_b_july);
a.equal(areas.length,7);
a(areas.some(([key])=>key==='1980-MO'));
a.equal(p.net_award_usd+p.insurance_reduction_usd,p.gross_award_usd);
a.deepEqual(r,{
 emergency_to_major_effective_days:1,major_effective_to_notice_days:40,major_effective_to_hud_artifact_days:173,
 hud_unmet_units_sum:2246,hud_approx_unmet_usd:(h.owner_unmet_tenths_usd_million+h.rental_unmet_tenths_usd_million)*1e5,
 jefferson_pa_net_award_usd:17722305,alabama_rounded_prior_vintage_magnitude_change_usd_million:-1,
 alabama_fy2019_numeric_cells:0,portfolio_reported_declaration_count:7,
 portfolio_rounded_prior_sum_usd_million:areas.reduce((z,[,text])=>z+absolute(text),0),
 portfolio_rounded_prior_print_usd_million:1584,portfolio_july_obligation_minus_expenditure_usd_million:34,
 illustrative_wrong_endpoint_bands:{county_public_assistance:3,hud_housing_need:4,alabama_drf_prior:6},
 admitted_target_rows:0
});
a.deepEqual([h.signed_initial_usd,h.closed_net_usd,h.original_receipt_timestamp],[null,null,null]);
console.log('14 typed arithmetic and eligibility outputs checked; no admitted target.');
