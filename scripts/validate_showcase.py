"""Validate the publicly approved vaccination research dashboard and data.

Only the grouped public annual tables are read; no private source rows or keys.
Requires the Python standard library only.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parents[1]
PAGE = REPO_ROOT / 'docs' / 'showcase' / 'index.html'
TABLE = REPO_ROOT / 'docs' / 'data' / 'annual_joint_context_2006_2019.csv'
DISEASE = REPO_ROOT / 'docs' / 'data' / 'cdc_us_reported_cases_2006_2019.csv'
SENSITIVITY = REPO_ROOT / 'docs' / 'data' / 'exploratory_correlation_sensitivity.csv'


def check() -> None:
    page = PAGE.read_text(encoding='utf-8')
    match = re.search(r'const DATA=(\[.*?\]);', page, flags=re.DOTALL)
    assert match, 'Embedded annual JSON missing from dashboard'
    embedded = json.loads(match.group(1))
    with TABLE.open(encoding='utf-8-sig', newline='') as f:
        public = list(csv.DictReader(f))
    assert len(embedded) == len(public) == 14
    assert [r['year'] for r in embedded] == list(range(2006, 2020))
    assert sum(int(row['distinct_texts']) for row in public) == 1_944_361
    assert sum(int(row['original_tweet_occurrences']) for row in public) == 2_285_081
    assert sum(int(row['english_screened_distinct']) for row in public) == 1_616_714
    for record, ref in zip(embedded, public):
        for field, value in record.items():
            assert field in ref, f'Unknown dashboard field: {field}'
            numeric = float(ref[field])
            assert abs(numeric - value) < 1e-7, (record['year'], field, numeric, value)

    with DISEASE.open(encoding='utf-8-sig', newline='') as f:
        disease_rows = list(csv.DictReader(f))
    assert len(disease_rows) == 14
    assert all(int(r['year']) == y for r, y in zip(disease_rows, range(2006, 2020)))
    with SENSITIVITY.open(encoding='utf-8-sig', newline='') as f:
        sensitivity_rows = list(csv.DictReader(f))
    assert len(sensitivity_rows) >= 12
    for label in ('#question', '#collection', '#findings', '#time', '#outbreaks', '#methods', '#resources',
                  '../data/annual_joint_context_2006_2019.csv',
                  '../data/exploratory_correlation_sensitivity.csv',
                  '../data/cdc_us_reported_cases_2006_2019.csv',
                  'A Decade of Vaccine Conversations', 'first annual changes',
                   'TWINT', 'JOGL', 'COLLECTION_PROVENANCE.md'):
        assert label in page, f'Missing disclosure/section/source: {label}'
    for sensitive in ('raw_tweet_text', 'tweet_user_id',
                      'KAGGLE_API_TOKEN', 'KAGGLE_KEY'):
        assert sensitive not in page, f'Unexpected private material: {sensitive}'
    # Assert disease case data and embedded join agree for each available year.
    for in_page, external in zip(embedded, disease_rows):
        assert int(external['us_measles_reported_cases']) == in_page['us_measles_cases']
        assert int(external['us_pertussis_reported_cases']) == in_page['us_pertussis_cases']
    print('SHOWCASE_VALIDATION_OK: 14 annual groups, validated denominators, cases, approved links')


if __name__ == '__main__':
    check()
