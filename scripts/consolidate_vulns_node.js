const fs = require('fs');
const path = require('path');
const DATA = path.resolve(__dirname, '..', 'data', 'results');
const OUT_DIR = path.resolve(__dirname, '..', 'evidence', 'reportes');
if (!fs.existsSync(OUT_DIR)) fs.mkdirSync(OUT_DIR, { recursive: true });
const outCsv = path.join(OUT_DIR, 'all-vulnerabilities.csv');
const headers = ['repo','source','package_name','current_version','vuln_id','vuln_severity','fix_version','message'];
const rows = [headers.join(',')];

for (const file of fs.readdirSync(DATA)) {
  const filePath = path.join(DATA, file);
  if (!file.endsWith('.json') && !file.endsWith('.sarif')) continue;
  let text;
  try { text = fs.readFileSync(filePath, 'utf8'); } catch (e) { console.error('read error', file, e); continue; }
  // copy file to evidence/reportes
  try { fs.writeFileSync(path.join(OUT_DIR, file), text); } catch (e) { console.error('copy error', file, e); }

  if (file.endsWith('-grype.json')) {
    const repo = file.replace('-grype.json','');
    try {
      const obj = JSON.parse(text);
      const vulns = obj.vulnerabilities || [];
      for (const v of vulns) {
        const cols = [repo, 'grype', v.package_name||'', v.current_version||'', v.vuln_id||'', v.vuln_severity||'', v.fix_version||'', '"'+(String(v.message||'').replace(/"/g,'""').replace(/\n/g,' ').slice(0,1000))+'"'];
        rows.push(cols.join(','));
      }
    } catch(e){ console.error('parse grype', file, e); }
  } else if (file.endsWith('-codeql.json') || file.endsWith('.sarif')) {
    const repo = file.replace(/(-codeql.json|_temp.sarif|.sarif)$/,'');
    try {
      const obj = JSON.parse(text);
      let results = obj.results || (obj.runs && obj.runs[0] && obj.runs[0].results) || [];
      for (const r of results) {
        const rule = r.ruleId || (r.rule && r.rule.id) || '';
        let message = '';
        if (r.message && typeof r.message === 'object') message = r.message.text || '';
        else message = r.message || (r.messageText && r.messageText.text) || '';
        const cols = [repo, 'codeql', rule, '', rule, '', '', '"'+String(message).replace(/"/g,'""').replace(/\n/g,' ').slice(0,1000)+'"'];
        rows.push(cols.join(','));
      }
    } catch(e){ console.error('parse codeql', file, e); }
  }
}
fs.writeFileSync(outCsv, rows.join('\n'), 'utf8');
console.log('wrote', outCsv, 'rows=', rows.length-1);
