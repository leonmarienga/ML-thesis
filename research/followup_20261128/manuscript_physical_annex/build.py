"""Build the additive physical-source supplement to the IMSR manuscript variant."""
from pathlib import Path
import argparse, csv, hashlib, io, json, collections

REPO='https://github.com/leonmarienga/ML-thesis'
INPUTS={
'base': ('dec3eafa1d8acc965f54917854769e4cb424da7a','research/followup_20261128/manuscript_imsr_annex/manifest.json','855eea25bb4bae6421c623ea90d5cd8008fc59587852201880e4cfa43cae3de0'),
'radial': ('638f8419f8ca655d082a2699b696ca929f9ac18c','research/followup_20261128/cfsds_radial_growth/result.json','829392b292614a3d4a2eb8088e0a71fbf5995c830414370ae1e903ee59a9a55a'),
'damping': ('ae8f78d4b795a5d2ad4647ddad454c2e20bc3505','cfsds_damping/result.json','953b7f6c3ff88e7ff621f091a3be164087694b26a1ba4aabec264e1c24920b11'),
'restarts': ('ae8f78d4b795a5d2ad4647ddad454c2e20bc3505','cfsds_damping/restart-audit.json','b1f8fbbfb35f9ca7146fe51b4c22d9f2b9d55831876e8adccb1d27cba731c974'),
'zero_rows': ('655e5de024a4c3bc78ca14b4692428005db4ef07','cfsds_damping/zero-fill-audit.json','5fe9e6464af0e89435ab4a82c6493654a421a0ecd862769eba7ffc2c160ad1d0'),
'nhc': ('5205fa05169de0e42489e34ba8c401aa87b474f4','nhc_as_issued/ledger.csv','63f9dd45862def97b1e785e9a46ba450bfd6125eca81efde75b72bf3aa5fabae'),
'wpc': ('a3bc617991f5c2d732b417ff8ef76d786747d4cc','nhc_handoff_fixtures/result.json','d06b71e126115c2f77488b76f14eb2c1d01eb2b3c68c106b6ebd5c4c53d9d1a8')
}
def dg(x):return hashlib.sha256(x).hexdigest()

def src(key,mode='tree'):
    c,p,_=INPUTS[key]
    return f"{REPO}/{mode}/{c}/{p if mode=='blob' else Path(p).parent}"

def read_all(folder):
    a={}
    for k,(_,_,h) in INPUTS.items():
        x=(folder/k).read_bytes()
        if dg(x)!=h:raise ValueError('input hash mismatch: '+k)
        a[k]=x.decode()
    return a

def integrate(a):
    R,D,Z,F,W=(json.loads(a[k]) for k in ['radial','damping','zero_rows','restarts','wpc'])
    N=list(csv.DictReader(io.StringIO(a['nhc'])))
    S=[x for x in N if x['lead_hours']]
    n=collections.Counter(x['status'] for x in S)
    assert len(S)==39 and len({x['storm_id'] for x in S})==13 and len(N)==40
    assert tuple(n[k] for k in ('documented_timing_supported','no_index_nomination_within_12h','clock_unresolved_or_after_cutoff','iem_candidate_inventory_incomplete','no_matching_iem_identity'))==(11,16,9,2,1)
    assert not R['passed'] and not D['synthetic_passed'] and len(W)==8 and sum(x['match'] for x in W)==6
    dyears=('2020','2021','2022')
    assert tuple(x['year'] for x in R['by_year'])==(2023,2024)
    assert all(not F[y].get('both_reconcile',0) for y in dyears)
    t13=['| Study and year | Fires | Days | Persistence | Real area shrinkage | Real radial | Tested challenger |',
         '| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
    for x in R['by_year']:
        t13.append(f"| Constant speed: {x['year']} | {x['scored_fires']} | {x['scored_days']:,} | {x['equal_fire_mae_persistence_ha']:.2f} | n/a | n/a | {x['equal_fire_mae_radial_ha']:.2f} |")
    for y in dyears:
        x=D['scores'][y]
        vals=' | '.join(f"{x['risks'][m]['equal_fire_mae_ha']:.2f}" for m in ('persistence','scale','radial_real','radial_hybrid'))
        t13.append(f"| Synthetic prior: {y} | {x['fires']} | {x['days']:,} | {vals} |")
    c=collections.Counter((x['lead_hours'],x['status']) for x in S)
    t14=['| Cutoff | Supported clocks | No recent edition | Outside clock tolerance | Inventory incomplete | KNHC identity unmatched |',
         '| --- | ---: | ---: | ---: | ---: | ---: |']
    for y in ('24','48','72'):
        vals=' | '.join(str(c[y,x]) for x in ('documented_timing_supported','no_index_nomination_within_12h','clock_unresolved_or_after_cutoff','iem_candidate_inventory_incomplete','no_matching_iem_identity'))
        t14.append(f"| +{y} hours | {vals} |")
    bounds='; '.join(f"{y}: [{D['scores'][y]['hybrid_minus_real_fire_bootstrap_95_ha'][0]:.2f}, {D['scores'][y]['hybrid_minus_real_fire_bootstrap_95_ha'][1]:+.2f}]" for y in dyears)
    appendix=f"""## Appendix E Retrospective physical records and decision-time provenance

### E.1 Archived Canadian wildfire growth

The Canadian Fire Spread Dataset (CFSDS) derives spatially interpolated progression from satellite detections and final perimeters. The archived v1.1 daily summaries were used for two retrospective comparisons, not treated as measurements available at the time of an incident. The [constant-speed trial]({src('radial')}) projected a fixed next-day increment in equivalent-circle radius, using two lagged cumulative areas and no fitting. The [damping comparison]({src('damping')}) trained on 2013–2017; 2018–2019 were descriptive, and the 2020–2022 archive seasons were held separately. It compared age-binned real-data shrinkage of yesterday's growth, a real-data radial damping model and a radial model that replaced one quarter of its fitting objective with error on simulated damping draws. That simulation used training states only. Both trials required same-fire consecutive calendar dates and adjacent growth to agree with cumulative-area changes to 0.01 ha. These design choices do not authenticate a decision-time feature.

**Table T13.** Mean absolute error (MAE, hectares) averaged first within fire and then equally across qualifying fires. The challenger is fixed constant radial speed in 2023–2024 and the synthetic-prior radial model in 2020–2022. The two trials have different seasons and no pooled performance claim.

{chr(10).join(t13)}

The constant-speed challenger was worse than persistence in both seasons. The synthetic-prior challenger reduced error versus unshrunk persistence in all three years but failed its predeclared comparisons against the closer real-data alternatives. The conditional paired 95% fire-bootstrap intervals for synthetic minus real-only radial MAE were {bounds}. Neither analysis validates a prospective forecast.

A post-result [transition audit]({src('restarts','blob')}) found {', '.join(str(F[y]['positive_after_published_zero_prior']) for y in dyears)} mapped zero-to-positive transitions in 2020–2022, respectively. Every transition failed the target-side reconciliation rule, including some that also failed on the preceding day. In the separately checked development seasons, all zero rows immediately preceding a mapped restart carried its later cumulative total: {Z['2018']['all_zero_rows_equal_subsequent_restart_cumulative']}/{Z['2018']['restart_with_previous_positive']} transition sequences in 2018 and {Z['2019']['all_zero_rows_equal_subsequent_restart_cumulative']}/{Z['2019']['restart_with_previous_positive']} in 2019 among sequences with an earlier positive observation. The [field audit]({src('zero_rows')}) therefore excludes that derived cumulative field as a verified earlier input. This does not establish the updated archive's exact preprocessing instructions. An alternative data source would need to establish at-date observation values, handle explicit zeros and gaps separately, and evaluate restarts on a fresh cohort.

### E.2 Archived tropical-cyclone forecast/advisories

The [39-cutoff feasibility audit]({src('nhc')}) locked 13 storms and retrospective landfall origins, then examined +24, +48 and +72 hour cutoffs. The latest NOAA forecast/advisory indexed within the preceding 12 hours was nominated. The audit compared the same storm, advisory number and full bulletin body across the NOAA Web and Iowa Environmental Mesonet (IEM) archives. It distinguished model initialization, declared issue and WMO header times instead of treating them as interchangeable. A declared issue or WMO time is still not a timestamp of when an independent person received the exact version.

**Table T14.** Status of the 39 fixed cutoffs. Each row has 13 cases. Header times outside the tolerance were 16–27 minutes earlier than the nominal issue; they are not demonstrated late public deliveries.

{chr(10).join(t14)}

An out-of-cohort Dorian correction shared nominal 15:00 UTC with its earlier edition but had distinct WMO header clocks (14:53 and 15:03) and a changed body. A [separate four-storm extraction check]({src('wpc')}) passed {sum(x['match'] for x in W)}/{len(W)} forecast/advisory fixtures. The Florence correction independently showed mismatched version counts under a nominal IEM key, even with both headers before nominal. The other exception, Ophelia .012, had an official Weather Prediction Center (WPC) forecast/advisory but no matching raw IEM bulletin in the queried window. An earlier targeted Helene check verified an exact WPC body against an archived IEM bulletin but did not recode the 39-cutoff cohort. These are acquisition and version-control results. No funding label, humanitarian delivery outcome or protected fiscal year was used.

### E.3 Source notes
- Barber, Q. E., Jain, P., Whitman, E., Thompson, D. K., Guindon, L., Parks, S. A., Wang, X., Hethcoat, M. G., & Parisien, M.-A. (2024). The Canadian Fire Spread Dataset. *Scientific Data, 11*, Article 764. https://doi.org/10.1038/s41597-024-03436-4. Publisher data and update archive: https://doi.org/10.17605/OSF.IO/F48RY.
- National Hurricane Center. *2017 Hurricane Season forecast verification report*. https://www.nhc.noaa.gov/verification/pdfs/Verification_2017.pdf. Official archive and product overview: https://www.nhc.noaa.gov/data/.
- National Weather Service. (2023). *Service Change Notice 23-18: Operational WPC tropical cyclone text products*. https://www.weather.gov/media/notification/pdf_2023_24/scn23-18_wpc_tropical_text_products_t2o.pdf.
- Iowa Environmental Mesonet. (2020). *NWS Text back to 1983*. https://mesonet.agron.iastate.edu/onsite/news.phtml?id=1408.
"""
    insertions=[
      ('## Chapter 1 Introduction\n','- **T13.** Archived Canadian wildfire growth: two strictly separate comparisons\n- **T14.** Forecast/advisory archive timing feasibility by fixed cutoff\n\n'),
      ('### 3.5 Allocation, legacy reinforcement learning and research interface\n','The physical-source supplement in Appendix E tests whether incident-time ordering is supported at the field and edition level. It distinguishes reconstructed observations from original issued versions and records unresolved timing explicitly. Its wildfire models use an archived growth endpoint; the cyclone audit scores provenance coverage, not skill.\n\n'),
      ('## Chapter 5 Discussion and limitations\n','The archived-growth and as-issued cyclone comparisons in Appendix E do not support adding these sources to the validated funding or allocation framework. The former found no qualifying gain from the synthetic radial prior; the latter found only partial support for archived edition timing.\n\n'),
      ('## Chapter 6 Conclusion\n','The follow-up shows why chronological splitting must be paired with an as-of source-data gate. In the wildfire archive, dated past rows can carry quantities from a later mapped restart; in the cyclone archive, an edition corrected later can retain the nominal time of the original. Retrospective ordering of rows, even with separate fires or storms, is insufficient to remove either failure mode.\n\n'),
    ]
    base=a['base']; out=base
    for m,x in insertions:
        if out.count(m)!=1 or x in base:raise ValueError('ambiguous editorial anchor '+m)
        out=out.replace(m,x+m,1)
    sep='\n\n' if not out.endswith('\n') else '\n'
    tail=sep+appendix
    rebuilt=out+tail
    check=rebuilt.removesuffix(tail)
    for _,x in insertions:
        assert check.count(x)==1
        check=check.replace(x,'',1)
    assert check==base
    return rebuilt,appendix,len(insertions)+1

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('raw',type=Path)
    p.add_argument('out',type=Path)
    x=p.parse_args()
    manuscript,annex,k=integrate(read_all(x.raw))
    x.out.mkdir(parents=True,exist_ok=False)
    for name,s in [('THESIS_PHYSICAL_FOLLOWUP.md',manuscript),('APPENDIX_E.md',annex)]:
        (x.out/name).write_bytes(s.encode())
    x.out.joinpath('manifest.json').write_text(json.dumps({
       'scope':'Editorial source only; no changes to original or private package',
       'source_exactly_restored_after_removing_insertions':True,'additions':k,
       'inputs':{key:{'sha256':h,'url':src(key,'blob'),
                     **({'note':'URL pins build manifest; supply its reconstructed full THESIS_FOLLOWUP.md, not the manifest.'} if key=='base' else {})}
                 for key,(_,_,h) in INPUTS.items()},
       'manuscript_sha256':dg(manuscript.encode()),'annex_sha256':dg(annex.encode())
    },indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
