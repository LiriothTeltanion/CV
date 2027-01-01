"""Offline application-pack integrity and translation parity checks.

PDF rendering/extraction is verified separately before the generated manifest is
committed. This check protects those reviewed bytes and the shared factual data
without claiming that a PDF signature proves a particular recruiter's ATS.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'applications'


def main() -> None:
    data = json.loads((BASE / 'resume-data.json').read_text(encoding='utf8'))
    manifest = json.loads((BASE / 'manifest.json').read_text(encoding='utf8'))
    version = (ROOT / 'VERSION').read_text(encoding='utf8').strip()
    assert data['version'] == manifest['version'] == version, 'Application versions disagree'
    assert data['sharedFacts']['education']['status'] == 'dates_only'
    assert data['identity']['email'] == 'kevincusnir@gmail.com'
    assert data['identity']['portfolio'] == 'https://kevincusnir.com/'
    assert set(data['general']) == {'en', 'es', 'he'}
    assert set(data['support']) == {'es'}
    project_ids = [item['id'] for item in data['sharedFacts']['projects']]
    experience_ids = {item['id'] for item in data['sharedFacts']['experience']}
    markers = {'en': 'in progress', 'es': 'en curso', 'he': 'בתהליך'}
    for language, cv in data['general'].items():
        assert [project['id'] for project in cv['projects']] == project_ids, 'Project translation drift'
        assert {entry['id'] for entry in cv['experience']} == experience_ids, 'Experience translation drift'
        assert markers[language] not in cv['education'], 'Outdated study status'
        assert '2025–2026' in cv['education']
        assert cv['direction'] == ('rtl' if language == 'he' else 'ltr')
    assert {entry['id'] for entry in data['support']['es']['experience']} == experience_ids
    assert 'en curso' not in data['support']['es']['education']
    assert len(manifest['files']) == 4
    for entry in manifest['files']:
        pdf = (BASE / entry['file']).read_bytes()
        html = (BASE / entry['html']).read_text(encoding='utf8')
        markdown = (BASE / entry['markdown']).read_text(encoding='utf8')
        assert pdf.startswith(b'%PDF-') and b'%%EOF' in pdf[-100:], 'Invalid PDF envelope'
        assert 10_000 < len(pdf) < 1_000_000, 'Unexpected PDF size'
        assert len(pdf) == entry['bytes'] and hashlib.sha256(pdf).hexdigest() == entry['sha256']
        assert data['identity']['email'] in html and data['identity']['email'] in markdown
        assert entry['portfolio'] == data['identity']['portfolio'] + entry['lang']
        assert entry['portfolio'] in html and entry['portfolio'] in markdown
        assert 'file:' not in html and ':\\Users\\' not in html, 'Local path leaked'
        assert '<html lang="he" dir="rtl">' in html if entry['lang'] == 'he' else '<html lang=' in html
    print(f'[OK] Application pack {version}: 3 equivalent general CVs + Spanish support variant; reviewed PDFs match hashes')


if __name__ == '__main__':
    main()
