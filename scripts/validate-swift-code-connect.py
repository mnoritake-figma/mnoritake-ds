#!/usr/bin/env python3
"""Validate coverage, labels and source references in the official CLI parse output."""
import json,re,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
docs=json.loads(Path(sys.argv[1]).read_text());coverage=json.loads((root/'docs/code-connect/swift-all/coverage.json').read_text())
ids=[re.search(r'node-id=([^&]+)',d['figmaNode'])[1].replace('-',':') for d in docs]
assert len(ids)==len(set(ids))==coverage['total'], 'Missing or duplicate connections'
ui={c['nodeId'] for c in coverage['components']};assert ui.issubset(ids)
icons=json.loads((root/'swift/code-connect/icons/Icons.figma.batch.json').read_text())['components'];assert len(icons)==coverage['iconRecords']
for d in docs:
 assert d['label']=='SwiftUI' and d['language']=='swift'
 assert d['templateData']['isParserless']
 path=d['source'].split('codex/swift-code-connect-verification/',1)[1]
 assert (root/path).is_file(),path
for c in coverage['components']:
 template=(root/c['template']).read_text()
 for p in c['properties']:
  assert json.dumps(p['name'],ensure_ascii=False) in template,(c['component'],p['name'])
  for option in p.get('variantOptions',[]):assert json.dumps(option,ensure_ascii=False) in template
config=json.loads((root/'figma.config.json').read_text())['codeConnect'];assert config['label']=='React' and 'swift/**' in config['exclude']
print(f"PASS: {len(ids)} unique SwiftUI connections; {len(ui)} UI definitions; {len(icons)} icons; all sources and enum options present")
