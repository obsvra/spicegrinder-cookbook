#!/usr/bin/env python3
"""Builds the RxNorm drug table read by the FhirMedicationRequestRender sample (TODO-119, D47) from the National Library of Medicine's
RxNorm Current Prescribable Content: for each drug named, its RxCUI and its name, exactly as NLM publishes them.

Usage:
  python3 build_rxnorm_table.py --rrf DIR/rrf/RXNCONSO.RRF --release 2026-11-02 [--names FILE] [--tty SCD] [--out rxnorm_prescriptions.csv]

Getting the data: download the current RxNorm_full_prescribe_MMDDYYYY.zip from NLM's RxNorm Files page
(https://www.nlm.nih.gov/research/umls/rxnorm/docs/rxnormfiles.html; no login or license needed for this subset) and unzip it; the
names file is rrf/RXNCONSO.RRF. --release is the release date in the zip's name (11022026 is 2026-11-02).

--names FILE   one drug name per line, exactly as RxNorm writes it (e.g. "atorvastatin 20 MG Oral Tablet"); '#' lines are comments.
               Without it, the 60 common generic prescriptions the bundled table holds. A name that isn't in the release is an
               error, so a table never silently loses a drug.
--tty SCD      the RxNorm term type the names must have: SCD (semantic clinical drug, the default), SBD (branded drug), and so on.
--all          every name of that term type in the release, instead of a list (all SCDs: about 12,000 rows, about 600 KB).

Attribution (NLM's terms for its data, www.nlm.nih.gov/databases/download.html): acknowledge NLM as the source clearly and
conspicuously; don't suggest NLM endorses your product; and if you redistribute the table, keep it current or say clearly that it
may not reflect NLM's most current data. The script writes all three into the table's header comment; keep it with the data."""
import argparse, os, sys

DEFAULT = """atorvastatin 20 MG Oral Tablet
atorvastatin 40 MG Oral Tablet
levothyroxine sodium 0.05 MG Oral Tablet
levothyroxine sodium 0.1 MG Oral Tablet
lisinopril 10 MG Oral Tablet
lisinopril 20 MG Oral Tablet
metformin hydrochloride 500 MG Oral Tablet
metformin hydrochloride 1000 MG Oral Tablet
amlodipine 5 MG Oral Tablet
amlodipine 10 MG Oral Tablet
24 HR metoprolol succinate 25 MG Extended Release Oral Tablet
metoprolol tartrate 25 MG Oral Tablet
omeprazole 20 MG Delayed Release Oral Capsule
omeprazole 40 MG Delayed Release Oral Capsule
simvastatin 20 MG Oral Tablet
simvastatin 40 MG Oral Tablet
losartan potassium 50 MG Oral Tablet
losartan potassium 100 MG Oral Tablet
gabapentin 300 MG Oral Capsule
hydrochlorothiazide 25 MG Oral Tablet
sertraline 50 MG Oral Tablet
sertraline 100 MG Oral Tablet
rosuvastatin calcium 10 MG Oral Tablet
rosuvastatin calcium 20 MG Oral Tablet
montelukast 10 MG Oral Tablet
escitalopram 10 MG Oral Tablet
pantoprazole 40 MG Delayed Release Oral Tablet
furosemide 20 MG Oral Tablet
furosemide 40 MG Oral Tablet
fluticasone propionate 0.05 MG/ACTUAT Metered Dose Nasal Spray
24 HR bupropion hydrochloride 150 MG Extended Release Oral Tablet
trazodone hydrochloride 50 MG Oral Tablet
tamsulosin hydrochloride 0.4 MG Oral Capsule
pravastatin sodium 40 MG Oral Tablet
carvedilol 6.25 MG Oral Tablet
meloxicam 15 MG Oral Tablet
clopidogrel 75 MG Oral Tablet
prednisone 10 MG Oral Tablet
prednisone 20 MG Oral Tablet
citalopram 20 MG Oral Tablet
amoxicillin 500 MG Oral Capsule
amoxicillin 875 MG / clavulanate 125 MG Oral Tablet
azithromycin 250 MG Oral Tablet
cephalexin 500 MG Oral Capsule
doxycycline hyclate 100 MG Oral Capsule
ciprofloxacin 500 MG Oral Tablet
glipizide 5 MG Oral Tablet
allopurinol 100 MG Oral Tablet
allopurinol 300 MG Oral Tablet
24 HR venlafaxine 75 MG Extended Release Oral Capsule
fluoxetine 20 MG Oral Capsule
duloxetine 60 MG Delayed Release Oral Capsule
spironolactone 25 MG Oral Tablet
warfarin sodium 5 MG Oral Tablet
apixaban 5 MG Oral Tablet
cyclobenzaprine hydrochloride 10 MG Oral Tablet
ibuprofen 800 MG Oral Tablet
famotidine 20 MG Oral Tablet
loratadine 10 MG Oral Tablet
cetirizine hydrochloride 10 MG Oral Tablet"""

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--rrf', required=True, help='RXNCONSO.RRF from the Current Prescribable Content release')
    ap.add_argument('--release', required=True, help='the release date, YYYY-MM-DD')
    ap.add_argument('--names')
    ap.add_argument('--tty', default='SCD')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--out', default=os.path.join(HERE, 'rxnorm_prescriptions.csv'))
    a = ap.parse_args()
    if a.names:
        with open(a.names, encoding='utf-8') as f:
            names = [l.strip() for l in f if l.strip() and not l.lstrip().startswith('#')]
    else:
        names = DEFAULT.split('\n')
    found = {}
    with open(a.rrf, encoding='utf-8') as f:
        for line in f:
            c = line.rstrip('\n').split('|')
            # RXNCONSO: RXCUI|LAT|TS|LUI|STT|SUI|ISPREF|RXAUI|SAUI|SCUI|SDUI|SAB|TTY|CODE|STR|SRL|SUPPRESS|CVF|
            if len(c) < 15 or c[11] != 'RXNORM' or c[12] != a.tty:
                continue
            if c[16:17] and c[16] not in ('N', ''):
                continue  # suppressed names
            found.setdefault(c[14], c[0])
    if a.all:
        rows = sorted(found.items())
    else:
        missing = [n for n in names if n not in found]
        if missing:
            sys.exit('build_rxnorm_table: not %s names in this release: %s' % (a.tty, '; '.join(missing)))
        rows = [(n, found[n]) for n in names]
    with open(a.out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# %d RxNorm %s drugs, each with its RxCUI and its name exactly as NLM publishes them.\n' % (len(rows), a.tty))
        f.write('# Source: U.S. National Library of Medicine, RxNorm Current Prescribable Content, release of %s\n' % a.release)
        f.write('# (https://www.nlm.nih.gov/research/umls/rxnorm/docs/prescribe.html), public domain, no license required.\n')
        f.write('# Courtesy of the National Library of Medicine. NLM does not endorse SpiceGrinder or any product built with it.\n')
        f.write('# This table is dated: it reflects the %s release and may not reflect the most current data available from NLM.\n' % a.release)
        f.write('# Rebuild or extend it with build_rxnorm_table.py (python3 build_rxnorm_table.py --help).\n')
        f.write('rxcui,name\n')
        for name, cui in rows:
            f.write('%s,%s\n' % (cui, '"%s"' % name.replace('"', '""') if ',' in name or '"' in name else name))
    print('build_rxnorm_table: wrote %s: %d %s rows' % (a.out, len(rows), a.tty))


if __name__ == '__main__':
    main()
