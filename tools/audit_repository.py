import json,re,subprocess
from pathlib import Path
root=Path.cwd()
paths=subprocess.check_output(['git','ls-files','-z']).decode().split('\0')
patterns={
 'private_key':rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
 'github_token':rb'gh[pousr]_[A-Za-z0-9]{30,}',
 'github_pat':rb'github_pat_[A-Za-z0-9_]{40,}',
 'openai_key':rb'sk-(?:proj-)?[A-Za-z0-9_-]{40,}',
 'aws_key':rb'AKIA[A-Z0-9]{16}',
}
findings=[]
for p in paths:
 if not p or not (root/p).is_file():continue
 data=(root/p).read_bytes()
 if b'\0' in data:continue
 for label,pattern in patterns.items():
  if re.search(pattern,data):findings.append({'path':p,'pattern':label})
forbidden=[p for p in paths if re.search(r'(^|/)(\.venv|node_modules|__pycache__)(/|$)|(^|/)\.env($|\.)',p)]
large=[{'path':p,'bytes':(root/p).stat().st_size} for p in paths if p and (root/p).is_file() and (root/p).stat().st_size>10_000_000]
history_findings = []
objects = {}
for commit in subprocess.check_output(['git','rev-list','--all']).decode().split():
    for line in subprocess.check_output(['git','ls-tree','-r',commit]).decode().splitlines():
        metadata, path = line.split('\t',1)
        mode, kind, oid = metadata.split()
        if kind == 'blob':
            objects.setdefault(oid,path)
for oid,path in objects.items():
    data = subprocess.check_output(['git','cat-file','blob',oid])
    if b'\0' in data:
        continue
    for label,pattern in patterns.items():
        if re.search(pattern,data):
            history_findings.append({'object':oid,'path':path,'pattern':label})
report=dict(history_blobs_checked=len(objects),history_secret_pattern_findings=history_findings,tracked_files=len([p for p in paths if p]),secret_pattern_findings=findings,forbidden_tracked_paths=forbidden,files_over_10MB=large,
            scope='Tracked working-tree text and unique blobs in local Git history; pattern scan is not a guarantee that no secret exists.')
Path('docs/testing/final-repository-audit.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
assert not findings and not history_findings and not forbidden and not large
