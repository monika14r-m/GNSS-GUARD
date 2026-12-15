# Research plan

## Research question
Can an explainable integrity monitor identify suspicious navigation fixes from recorded GNSS outputs while controlling false alarms under benign motion and degraded signal quality?

## Evaluation
Keep recording sessions separated across train/validation/test. Report precision, recall, F1, false alarms per hour and detection delay. Include nominal routes, stops, turns, multipath-like jumps, outages and low-quality fixes. Record dataset provenance and thresholds.

## Limitations
NMEA position-level monitoring cannot reliably identify every sophisticated spoofing attack and does not expose raw correlator, carrier or pseudorange observables. Stronger receiver-level research requires suitable recorded measurements and labelled data.
