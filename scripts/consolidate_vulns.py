import json
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RESULTS = ROOT / 'data' / 'results'
EVIDENCE_REPORTS = ROOT / 'evidence' / 'reportes'
EVIDENCE_REPORTS.mkdir(parents=True, exist_ok=True)

# Copy relevant files and consolidate vulnerabilities from grype outputs
csv_path = EVIDENCE_REPORTS / 'all-vulnerabilities.csv'
fields = ['repo','source','package_name','current_version','vuln_id','vuln_severity','fix_version','message']

with open(csv_path, 'w', newline='', encoding='utf-8') as csvf:
    writer = csv.DictWriter(csvf, fieldnames=fields)
    writer.writeheader()

    for f in DATA_RESULTS.glob('*'):
        name = f.name
        # copy file to evidence/reportes
        try:
            dst = EVIDENCE_REPORTS / name
            dst.write_bytes(f.read_bytes())
        except Exception as e:
            print(f"could not copy {f}: {e}")
            continue

        # consolidate from grype jsons
        if name.endswith('-grype.json'):
            repo = name.replace('-grype.json','')
            try:
                obj = json.loads(f.read_text(encoding='utf-8'))
            except Exception as e:
                print(f"failed to parse {f}: {e}")
                continue
            vulns = obj.get('vulnerabilities', [])
            for v in vulns:
                writer.writerow({
                    'repo': repo,
                    'source': 'grype',
                    'package_name': v.get('package_name',''),
                    'current_version': v.get('current_version',''),
                    'vuln_id': v.get('vuln_id',''),
                    'vuln_severity': v.get('vuln_severity',''),
                    'fix_version': v.get('fix_version',''),
                    'message': v.get('message','').replace('\n',' ')[:1000]
                })

        # attempt to extract CodeQL issues
        if name.endswith('-codeql.json') or name.endswith('.sarif'):
            repo = name.split('-codeql.json')[0].split('_temp.sarif')[0]
            try:
                obj = json.loads(f.read_text(encoding='utf-8'))
            except Exception:
                continue
            # CodeQL JSONs often have 'results' array
            results = obj.get('results') or obj.get('runs') and obj.get('runs')[0].get('results') if obj.get('runs') else []
            if not results:
                # try SARIF runs
                results = []
            for r in results:
                rule = r.get('ruleId') or r.get('rule', {}).get('id', '')
                message = ''
                if isinstance(r.get('message'), dict):
                    message = r.get('message', {}).get('text','')
                else:
                    message = r.get('message','')
                writer.writerow({
                    'repo': repo,
                    'source': 'codeql',
                    'package_name': rule,
                    'current_version': '',
                    'vuln_id': rule,
                    'vuln_severity': '',
                    'fix_version': '',
                    'message': (message or '')[:1000]
                })

print('Consolidation complete. CSV at', csv_path)
