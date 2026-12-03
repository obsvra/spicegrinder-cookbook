#!/usr/bin/env python3
"""Builds an ICD-10-CM code table for FhirConditionRender's codeTable (TODO-116, D49) from CDC's ICD-10-CM codes file
(icd10cm-codes-YYYY.txt in CDC's icd10cm-code-descriptions-YYYY.zip).

Usage:
  python3 build_icd10cm_table.py --codes DIR/icd10cm-codes-2027.txt --fiscal-year 2027 [--list FILE | --all] [--out FILE]

Getting the data: CDC NCHS, https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/ICD10CM/<year>/ (the code descriptions zip).
--list FILE  codes to keep, one per line, without dots (E119); '#' lines are comments. A code not in the file is an error.
             Without it, the bundled common-diagnosis list (106 codes).
--all        every code in the file (about 75,000 rows, about 6 MB): build it locally and pass it to the render's codeTable.
The table keeps CDC's codes (no dots) and long descriptions unchanged; only the layout changes (CDC's fixed-width lines become
code<TAB>description). Attribution: Source: CDC. ICD-10-CM is published by CDC's National Center for Health Statistics, the U.S.
clinical modification of WHO's ICD-10 (WHO leaves national modifications to the national authorities); it is otherwise available on
CDC's website for no charge, and its use does not imply endorsement by CDC, HHS or the U.S. Government. The script writes this
into the table's header comment; keep it with the data."""
import argparse, os, sys

COMMON = """I10 E119 E785 E782 E1165 E1122 E1140 E039 E669 E6601 E559 D649 D509 K219 K5900 K589 K5730 N390 N400 N1830 N189 J069 J029
J0190 J209 J189 J45909 J449 J441 J301 J329 R059 R0602 R509 R519 R109 R1084 R110 R197 R42 R5383 R739 R030 R0789 M5459 M5450 M542
M25561 M25562 M1990 M1711 M1712 M797 M7910 M62838 G4733 G43909 G479 G8929 F329 F419 F411 F3341 F909 F17210 F1010 Z0000 Z0001 Z23
Z1231 Z1211 Z79899 Z7901 Z7984 Z7982 Z87891 Z9181 Z6841 I480 I2510 I509 I639 I739 I872 H6690 H1013 H5213 L309 L089 L700 B349 B370
A084 A499 S83511A S93401A T7840XA W19XXXA O0901 O80 Z3A20 Z331 E871 E876 D72829 R7303""".split()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--codes', required=True)
    ap.add_argument('--fiscal-year', required=True)
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--list')
    g.add_argument('--all', action='store_true')
    ap.add_argument('--out')
    a = ap.parse_args()
    table = {}
    order = []
    with open(a.codes, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\r\n')
            if not line.strip():
                continue
            code, desc = line[:7].strip(), line[8:].strip()
            if not code or not desc:
                sys.exit('build_icd10cm_table: a line is not CDC\'s codes layout (code in columns 1-7, description from 9): ' + line)
            table[code] = desc
            order.append(code)
    if a.all:
        keep = order
    else:
        if a.list:
            with open(a.list, encoding='utf-8') as f:
                keep = [l.strip() for l in f if l.strip() and not l.lstrip().startswith('#')]
        else:
            keep = COMMON
        missing = [c for c in keep if c not in table]
        if missing:
            sys.exit('build_icd10cm_table: not valid FY%s ICD-10-CM codes: %s' % (a.fiscal_year, ', '.join(missing)))
    out = a.out or 'icd10cm_common_%s.tsv' % a.fiscal_year
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# %d ICD-10-CM codes valid for FY%s and their long descriptions, unchanged (code<TAB>description; no dots).\n' % (len(keep), a.fiscal_year))
        f.write('# Source: CDC. Centers for Disease Control and Prevention, National Center for Health Statistics, ICD-10-CM FY%s code descriptions\n' % a.fiscal_year)
        f.write('# (https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Publications/ICD10CM/%s/), otherwise available on CDC\'s website for no charge.\n' % a.fiscal_year)
        f.write('# ICD-10-CM is the U.S. clinical modification of WHO\'s ICD-10. Its use does not imply endorsement by CDC, HHS or the U.S. Government.\n')
        f.write('# Built by build_icd10cm_table.py (python3 build_icd10cm_table.py --help).\n')
        f.write('code\tdescription\n')
        for c in keep:
            f.write('%s\t%s\n' % (c, table[c]))
    print('build_icd10cm_table: wrote %s: %d codes' % (out, len(keep)))


if __name__ == '__main__':
    main()
