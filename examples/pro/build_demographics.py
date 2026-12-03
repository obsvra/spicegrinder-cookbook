#!/usr/bin/env python3
"""Builds a demographics table for the Demographics component (TODO-113, D42) from the U.S. Census Bureau's American Community
Survey (ACS) 5-year estimates, for any state or the whole US, by town, place or county. No API key is needed: the Census Bureau's
table-based Summary File is streamed from www2.census.gov and only the requested rows are kept.

Usage:
  python3 build_demographics.py --states MA [--level town] [--vintage 2024] [--out demographics_ma_towns.csv]
  python3 build_demographics.py --states NY,NJ,CT --level county --out demographics_tristate_counties.csv
  python3 build_demographics.py --all-states --level county --out demographics_us_counties.csv
  python3 build_demographics.py --states MA --from DIR          (DIR holds b01001.dat, b02001.dat, b03003.dat, b19001.dat, geos.txt
                                                                 already extracted from the files below: any superset works)
Options:
  --states AB,CD     state abbreviations (USPS: MA, NY, PR, DC, ...); or --all-states (the 50 states, DC and Puerto Rico)
  --level            town   = county subdivisions (summary level 060: New England towns, townships, minor civil divisions, CCDs)
                     place  = incorporated places and census-designated places (summary level 160: cities, villages, CDPs)
                     county = counties and county equivalents (summary level 050)
  --vintage YYYY     the last year of the 5-year period (2024 = the 2020-2024 estimates; the default); the Census Bureau publishes
                     each vintage in December of the following year
  --out FILE         the table to write (default demographics_<states>_<level>s.csv beside this script)
  --accessed DATE    the access date written in the citation (default today)

What is downloaded: one national file per table (about 200 MB each for B01001, B02001, B03003 and B19001) and the geography file
(about 90 MB), read as they stream: about 900 MB of transfer, whatever the scope. The table written is small (Massachusetts towns:
105 KB; all US counties: about 1 MB; all US towns: about 10 MB).

Where to put the file: anywhere a model can read it. A FlatFile with a relative file= reads it from the model's own folder, so put it
beside your model (or give the path in file=). Read it with
  <FlatFile name="Town" file="demographics_ny_counties.csv" mode="weighted" weightColumn="0" skipHeader="true" textColumns="1,2"/>

Attribution: ACS estimates are U.S. government works in the public domain (17 U.S.C. 105). No license is needed, but the Census Bureau
asks to be cited by table, product, vintage, URL and access date (census.gov/about/policies/citation.html); this script writes that
citation into the table's header comment. Keep it with the data. Do not suggest that the Census Bureau endorses your product. The
Census Data API's attribution line does not apply here: this script does not use the API.

Each row: population (the weight), place, area (the county for --level town, the state otherwise), then counts: 46 sex by age (B01001:
male then female, 23 age bands each), 7 race (B02001: White alone, Black or African American alone, American Indian and Alaska Native
alone, Asian alone, Native Hawaiian and Other Pacific Islander alone, Some Other Race alone, Two or More Races), 2 Hispanic or Latino
origin (B03003: not Hispanic, Hispanic) and 16 households by income (B19001). Rows with no population, or with no households, are
dropped (the component could not draw an income for them); the script says how many."""
import argparse, datetime, io, os, sys, urllib.request

TABLES = {'b01001': 49, 'b02001': 10, 'b03003': 3, 'b19001': 17}
LEVELS = {'town': '0600000US', 'place': '1600000US', 'county': '0500000US'}
NAMES = {'b01001': 'Sex by Age', 'b02001': 'Race', 'b03003': 'Hispanic or Latino Origin', 'b19001': 'Household Income in the Past 12 Months'}
HERE = os.path.dirname(os.path.abspath(__file__))

def base(v):
    return 'https://www2.census.gov/programs-surveys/acs/summary_file/%d/table-based-SF' % v

def stream(url, keep):
    with urllib.request.urlopen(url, timeout=1800) as r:
        first = True
        for raw in io.TextIOWrapper(r, encoding='utf-8', errors='replace'):
            if first or keep(raw):
                yield raw.rstrip('\n')
            first = False

def source(name, args, keep):
    if args.from_dir:
        with open(os.path.join(args.from_dir, name), encoding='utf-8') as f:
            first = True
            for l in f:
                if first or keep(l): yield l.rstrip('\n')
                first = False
    elif name == 'geos.txt':
        yield from stream(base(args.vintage) + '/documentation/Geos%d5YR.txt' % args.vintage, keep)
    else:
        yield from stream(base(args.vintage) + '/data/5YRData/acsdt5y%d-%s' % (args.vintage, name), keep)

def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--states')
    g.add_argument('--all-states', action='store_true')
    ap.add_argument('--level', choices=sorted(LEVELS), default='town')
    ap.add_argument('--vintage', type=int, default=2024)
    ap.add_argument('--out')
    ap.add_argument('--from', dest='from_dir')
    ap.add_argument('--accessed', default=datetime.date.today().isoformat())
    args = ap.parse_args()
    prefix = LEVELS[args.level]
    want = None if args.all_states else {s.strip().upper() for s in args.states.split(',') if s.strip()}
    # the geography file names every row and gives its state; it decides which GEO_IDs are kept
    it = source('geos.txt', args, lambda l: prefix in l)
    head = next(it).split('|')
    gi, ni, si = head.index('GEO_ID'), head.index('NAME'), head.index('STUSAB')
    geo = {}
    for l in it:
        c = l.split('|')
        if not c[gi].startswith(prefix): continue
        if want is not None and c[si].upper() not in want: continue
        geo[c[gi]] = (c[ni], c[si].upper())
    if not geo: sys.exit('build_demographics: no %s rows for %s in the %d geography file' % (args.level, args.states or 'any state', args.vintage))
    found = {s for _, s in geo.values()}
    if want is not None and want - found: sys.exit('build_demographics: no rows for ' + ', '.join(sorted(want - found)) + ' (USPS abbreviations: MA, NY, PR, DC, ...)')
    t = {}
    for k, n in TABLES.items():
        it = source('%s.dat' % k, args, lambda l: l.split('|', 1)[0] in geo)
        hd = next(it).split('|')
        est = [i for i, h in enumerate(hd) if '_E' in h]
        assert len(est) == n, (k, len(est))
        t[k] = {}
        for l in it:
            c = l.split('|')
            if c[0] in geo: t[k][c[0]] = [int(float(c[i])) if c[i] not in ('', 'null') else 0 for i in est]
    rows, dropped = [], 0
    for gid in sorted(geo):
        name, st = geo[gid]
        if any(gid not in t[k] for k in TABLES): dropped += 1; continue
        a, r, h, inc = t['b01001'][gid], t['b02001'][gid], t['b03003'][gid], t['b19001'][gid]
        if a[0] <= 0 or sum(inc[1:17]) <= 0 or sum(r[1:8]) <= 0 or sum(h[1:3]) <= 0 or sum(a[2:25]) + sum(a[26:49]) <= 0:
            dropped += 1; continue
        parts = [p.strip() for p in name.split(', ')]
        if args.level == 'town': place, area = ', '.join(parts[:-2]) or parts[0], parts[-2] if len(parts) > 2 else parts[-1]
        else: place, area = ', '.join(parts[:-1]) or parts[0], parts[-1]
        rows.append([a[0], place, area] + a[2:25] + a[26:49] + r[1:8] + h[1:3] + inc[1:17])
    scope = 'all states, DC and Puerto Rico' if want is None else ', '.join(sorted(found))
    out = args.out or os.path.join(HERE, 'demographics_%s_%ss.csv' % ('us' if want is None else '_'.join(sorted(found)).lower(), args.level))
    header = ['population', 'place', 'area'] + ['m%02d' % i for i in range(23)] + ['f%02d' % i for i in range(23)] \
        + ['white', 'black', 'aian', 'asian', 'nhpi', 'other', 'twoplus', 'not_hispanic', 'hispanic'] + ['inc%02d' % i for i in range(16)]
    kind = {'town': 'towns and other county subdivisions', 'place': 'places (cities, villages, census-designated places)', 'county': 'counties'}[args.level]
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# %s of %s: %d rows, each with its population by sex and age band, race, Hispanic or Latino origin and households\n' % (kind.capitalize(), scope, len(rows)))
        f.write('# by income (%d rows without population or households left out).\n' % dropped)
        f.write('# Source: U.S. Census Bureau, %s, American Community Survey %d-%d 5-Year Estimates, table-based Summary File,\n'
                % ('; '.join('"%s" (%s)' % (NAMES[k], k.upper()) for k in TABLES), args.vintage - 4, args.vintage))
        f.write('# %s/, accessed %s. A U.S. government work in the public domain; aggregate estimates only (no microdata).\n' % (base(args.vintage), args.accessed))
        f.write('# Columns: population, place, area (%s), then the counts the Demographics component reads. Rebuild or extend with\n' % ('the county' if args.level == 'town' else 'the state'))
        f.write('# build_demographics.py (python3 build_demographics.py --help).\n')
        f.write(','.join(header) + '\n')
        for row in rows:
            f.write(','.join('"%s"' % x.replace('"', '""') if isinstance(x, str) and (',' in x or '"' in x) else str(x) for x in row) + '\n')
    print('build_demographics: wrote %s: %d rows (%d dropped), %d bytes' % (out, len(rows), dropped, os.path.getsize(out)))

if __name__ == '__main__':
    main()
