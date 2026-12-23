#!/usr/bin/env python3
"""Build data/diabetes.csv from the World Health Organization's Global Health Observatory API.

Share of adults with diabetes and share of them treated, by country, sex and year. WHO's terms are recorded in
datapackage.json. Standard library plus curl.
"""
import csv, json, subprocess, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = 'https://ghoapi.azureedge.net/api/'
UA = 'DataHub (datahub.io)'
SERIES = [('NCD_DIABETES_PREVALENCE_CRUDE', 'AGEGROUP_YEARS18-PLUS', 'diabetes_percent'),
          ('NCD_DIABETES_PREVALENCE_AGESTD', 'AGEGROUP_YEARS18-PLUS', 'diabetes_percent_age_adjusted'),
          ('NCD_DIABETES_TREATMENT_CRUDE', 'AGEGROUP_YEARS30-PLUS', 'treated_percent')]
SEX = {'SEX_BTSX': 'all', 'SEX_FMLE': 'women', 'SEX_MLE': 'men'}
GROUPS = {'GLOBAL': 'World', 'WB_LI': 'Low-income countries', 'WB_LMI': 'Lower-middle-income countries',
          'WB_UMI': 'Upper-middle-income countries', 'WB_HI': 'High-income countries'}
NAMES = {
    'Bolivia (Plurinational State of)': 'Bolivia', 'Brunei Darussalam': 'Brunei', 'Congo': 'Congo (Brazzaville)',
    "Democratic People's Republic of Korea": 'North Korea', 'Republic of Korea': 'South Korea', 'Iran (Islamic Republic of)': 'Iran',
    "Lao People's Democratic Republic": 'Laos', 'Micronesia (Federated States of)': 'Micronesia', 'Naoero': 'Nauru',
    'Netherlands (Kingdom of the)': 'Netherlands', 'Republic of Moldova': 'Moldova', 'Russian Federation': 'Russia',
    'Syrian Arab Republic': 'Syria', 'Türkiye': 'Turkey', 'United Republic of Tanzania': 'Tanzania', 'Viet Nam': 'Vietnam',
    'United Kingdom of Great Britain and Northern Ireland': 'United Kingdom', 'United States of America': 'United States',
    'Venezuela (Bolivarian Republic of)': 'Venezuela', 'occupied Palestinian territory, including east Jerusalem': 'Palestinian territories',
}


def get(path):
    for n in range(4):
        r = subprocess.run(['curl', '-sSfg', '-m', '300', '-A', UA, API + path], capture_output=True)
        if r.returncode == 0:
            return json.loads(r.stdout)['value']
        time.sleep(15 * (n + 1))
    raise SystemExit(f'{path}: {r.stderr.decode()}')


def main():
    titles = {c['Code']: c['Title'] for c in get('DIMENSION/COUNTRY/DimensionValues')}
    rows = {}
    for code, age, col in SERIES:
        for r in get(f"{code}?$filter=Dim2%20eq%20'{age}'"):
            place = r['SpatialDim']
            if r['Dim2'] != age or r['SpatialDimType'] == 'REGION':
                continue
            assert (r['SpatialDimType'] == 'COUNTRY') == (place not in GROUPS), r
            area = GROUPS.get(place) or NAMES.get(titles[place], titles[place])
            k = (place in GROUPS, area, SEX[r['Dim1']], r['TimeDim'], '' if place in GROUPS else place)
            row = rows.setdefault(k, {})
            assert col not in row and 0 < r['Low'] <= r['NumericValue'] <= r['High'] < 100, r
            row[col], row[col + '_low'], row[col + '_high'] = (f'{r[x]:.1f}' for x in ('NumericValue', 'Low', 'High'))
    assert all(len(v) == 9 for v in rows.values())
    cols = [c + s for _, _, c in SERIES for s in ('', '_low', '_high')]
    with open(ROOT / 'data/diabetes.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['year', 'area', 'country_code', 'area_type', 'sex', *cols])
        for k in sorted(rows):
            w.writerow([k[3], k[1], k[4], 'group' if k[0] else 'country', k[2], *(rows[k][c] for c in cols)])
    print(len(rows), 'rows', len({k[1] for k in rows}), 'areas', min(k[3] for k in rows), max(k[3] for k in rows))


main()
