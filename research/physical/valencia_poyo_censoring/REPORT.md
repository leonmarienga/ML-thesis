# Valencia, 29 October 2024: when the gauge stops during the flood

**Authentic document evidence verified. No native decision-time row or complete
peak target admitted.** The fixed case is the Rambla del Poyo crossing with the
A-3 at Riba-roja de Túria. This is one episode and adds no FEMA target.
The question is about censoring and availability, not the adequacy of any warning.

## What the records establish

1. The [CHJ episode report, §2.1 table and §2.3](https://saih.chj.es/docs/20241029-1104Informe-Episodio-C-version2.pdf#page=14)
   lists **4.899 m** and **2,282.90 m³/s** at the printed clock **18:55**.
   Both are starred as final values before sensor loss and are preliminary
   estimates under the table note. The separate chart ends, and the narrative
   attributes the cutoff to flood damage. This is neither a verified high-water
   mark nor proof that runoff peaked at 18:55. The unobserved later part of the
   hydrograph is not zero. Because the archived value is preliminary, do
   not use it as a metrologically exact lower bound on the physical peak.
   This is informative loss of measurement, not an ordinary short random gap.
2. The [4 November Ministry process note](https://www.chj.es/es-es/ciudadano/Atencionalciudadano/Documents/PDF2-20241104_NdP.%20Proceso%20de%20informaci%C3%B3n%20sobre%20medici%C3%B3n%20de%20caudales.pdf#page=2)
   says CHJ posted data at five-minute intervals during the event and describes
   an **18:43** flow communication of **1,686 m³/s** to civil protection and a
   sensor-loss entry of **2,282 m³/s** at **18:55**. These are provider-reported
   accounts; a cadence statement is not a log of when a particular value appeared.
   The terminal value agrees in order of magnitude and time with the later
   CHJ report but differs by 0.90 in printed precision. Do not infer a rounding
   rule, establish independent measurements or treat 18:43 as a sampling time.
3. The [Ministry's corrected chronology](https://www.chj.es/es-es/ciudadano/Atencionalciudadano/Documents/PDF3-20241104_NdP_CHJ_Barranco_Poyo%20%282%29.pdf#page=2)
   prints a 264 m³/s gauge figure at **12:07**; the separate process note
   prints the equally sized communication at **12:09**. The corrected chronology
   anomalously prints a November event date despite its 4 November header. Keep
   the two values and their roles without asserting a verified two-minute lag,
   receipt or identity of a particular sample. Neither retrospective press
   document is an original message record.
4. The [AEMET episode study, §4.2.1](https://www.aemet.es/documentos/es/conocermas/recursos_en_linea/publicaciones_y_estudios/estudios/estudio_28_oct_4_nov_2024.pdf)
   describes an observed red rainfall warning at **07:36** for Litoral sur and
   a **09:41** red upgrade for Litoral norte and Interior norte. These are
   summarized meteorological issue events, not local flood observations, a
   substitute for a geocoded CAP record, or proof of alert receipt. The second
   Ministry note's 07:31 reference is not silently joined to AEMET's 07:36
   edition. Preserve clock tokens as printed; do not apply the AEMET §3 UTC
   convention to all records. No cross-source clock subtraction is reported.

## Admission and follow-up

The public [current SAIH channel entry](https://saih.chj.es/aforos/13873) is
indexed as **0O04**, with a matching N-III place name. Its live path required
access verification; neither its historical instrument epoch nor exact native
records were retrieved. The indexed report tables and publisher press PDF text
were enough for documentary checks but not a binary dataset checksum or
historical receipt proof. The present location name cannot supply a datum,
version, original sampling interval or downstream delivery clock.

The [register](RECORDS.tsv) contains eight explicitly typed document rows.
The fail-closed [admission check](check_gate.py) accepts none as native
decision-time features. Eleven fictional controls check exact receipt with
offsets, missing data, wrong version, later availability, impossible clock
order and modeled substitution. Run `python -B -I -S check_gate.py | cmp CHECK.json`.
A following review can look for the historical gauge/channel epoch, timestamped
native provisional and revised samples, rating/quality flags and a public or
recipient-side time record for the exact version. A reconstruction or another
gauge may constrain an interval in a different evaluated design, but must not
turn this clipped series into observed truth.

No field score, fit, live operational decision, alert effectiveness estimate,
FY2025 reads or fixed package change. Preserve the result as a separately
versioned RQ2/RQ3 evidence-admission example.
