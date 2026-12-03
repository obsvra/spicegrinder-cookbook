#!/usr/bin/env python3
"""Builds an ICD-10-PCS code table for FhirProcedureRender's codeTable (TODO-121, D50) from CMS's ICD-10-PCS codes file
(icd10pcs_codes_YYYY.txt in CMS's "ICD-10-PCS codes file" zip).

Usage:
  python3 build_icd10pcs_table.py --pcs DIR/icd10pcs_codes_2027.txt --fiscal-year 2027 [--list FILE | --all] [--out FILE]

Getting the data: CMS, https://www.cms.gov/medicare/coding-billing/icd-10-codes, the fiscal year's ICD-10-PCS codes file (no login).
--list FILE  codes to keep, one per line; '#' lines are comments. A code not in the file is an error. Without it, the bundled
             common-procedure list (40 codes).
--all        every code in the file (about 79,000 rows): build it locally and pass it to the render's codeTable.
The table keeps CMS's codes and long descriptions unchanged; only the layout changes (CMS's fixed-width lines become
code<TAB>description). Attribution: Source: CMS. ICD-10-PCS is maintained by the Centers for Medicare & Medicaid Services (WHO
leaves national modifications of ICD-10 to the national authorities); it is available on CMS's website for no charge, and its use
does not imply endorsement by CMS, HHS or the U.S. Government. The script writes this into the table's header comment."""
import argparse, sys

PCS = """0SRC0J9 0SRD0J9 0SR9019 0SRB019 10E0XZZ 10D00Z1 0DTJ4ZZ 0FT44ZZ 5A1955Z 5A1945Z 30233N1 02703ZZ 027034Z 4A023N7 0BH17EZ 0UT90ZZ
0T9B70Z 0HQ9XZZ 3E0234Z 0DJ08ZZ 0DJD8ZZ 0FBG0ZX 0Q890ZZ 0QS606Z 0SG00AJ 0RG10A0 0DTN4ZZ 0WQF0ZZ 0YQ50ZZ 0JH60XZ 02HV33Z 5A09357 0B110F4
3E013GC 8E0W4CZ 0VTT0ZZ 0D160ZA 0CTJ0ZZ 07B70ZX 0HBT0ZZ""".split()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--pcs', required=True)
    ap.add_argument('--fiscal-year', required=True)
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--list')
    g.add_argument('--all', action='store_true')
    ap.add_argument('--out')
    a = ap.parse_args()
    table, order = {}, []
    with open(a.pcs, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\r\n')
            if not line.strip():
                continue
            code, desc = line[:7].strip(), line[8:].strip()
            if not code or not desc:
                sys.exit('build_icd10pcs_table: a line is not CMS\'s codes layout (code in columns 1-7, description from 9): ' + line)
            table[code] = desc
            order.append(code)
    if a.all:
        keep = order
    else:
        if a.list:
            with open(a.list, encoding='utf-8') as f:
                keep = [l.strip() for l in f if l.strip() and not l.lstrip().startswith('#')]
        else:
            keep = PCS
        missing = [c for c in keep if c not in table]
        if missing:
            sys.exit('build_icd10pcs_table: not FY%s ICD-10-PCS codes: %s' % (a.fiscal_year, ', '.join(missing)))
    out = a.out or 'icd10pcs_common_%s.tsv' % a.fiscal_year
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# %d ICD-10-PCS codes valid for FY%s and their long descriptions, unchanged (code<TAB>description).\n' % (len(keep), a.fiscal_year))
        f.write('# Source: CMS. Centers for Medicare & Medicaid Services, ICD-10-PCS FY%s codes file (https://www.cms.gov/medicare/coding-billing/icd-10-codes),\n' % a.fiscal_year)
        f.write('# available on CMS\'s website for no charge. Its use does not imply endorsement by CMS, HHS or the U.S. Government.\n')
        f.write('# Built by build_icd10pcs_table.py (python3 build_icd10pcs_table.py --help).\n')
        f.write('code\tdescription\n')
        for c in keep:
            f.write('%s\t%s\n' % (c, table[c]))
    print('build_icd10pcs_table: wrote %s: %d codes' % (out, len(keep)))


if __name__ == '__main__':
    main()
