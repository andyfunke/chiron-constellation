"""Render README navigation from the wrapper lock and a pinned mechanical snapshot."""
import hashlib, json, sys
from pathlib import Path
from urllib.parse import quote

ROOT=Path(__file__).resolve().parent
WRAPPER='skills/chiron-constellation/'
LOCK=WRAPPER+'references/constellation-lock.json'
ERA='f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a'
GITHUB='https://github.com/'
BASE=GITHUB+'andyfunke/constellation/blob/'+ERA+'/'
MARK='<!-- generated navigation -->'
roles={
'horus':'Schedules ready work, collects receipts and checks the assembled result.',
'triple-hecate':'Enumerates cases and tests which obligations are necessary.',
'trismegistus':'Turns a promise into duties and checks whether the evidence recovers them.',
'jacquard':'Structures specifications as executable rows and dependencies.',
'lovelace':'Checks intermediate states and compares retained obligations.',
'janus':'Compares alternative outcomes and counterexamples.',
'ariadne':'Investigates a stopped run using its evidence.',
'reaper':'Groups failures for diagnosis in the recovery procedure.',
'legis':'Compiles the instructions and their execution order.',
'canary':'Captures observations at the boundaries under test.',
'supergit':'Links identities, revisions, evidence and replay.',
'chiron-ledgers':'Records events and telemetry.',
'archimedes':'Tracks test obligations and their witnesses.',
'testgen':'Generates tests from admitted rows.',
'codegen':'Builds candidate code from the rows.',
'oraclecompiler':'Compiles expected observations for checking results.'}
def url(mod,f):
    return GITHUB+f.get('repo',mod['repo'])+'/blob/'+f.get('commit',mod['commit'])+'/'+quote(f['repository_path'])

def render(label,manifest,base):
    modules=manifest['skills']
    size=sum(len(m['files']) for m in modules.values())
    lines=['## '+label+' map','',f'{len(modules)} modules · {size} registered files · [Wrapper]({base+WRAPPER}SKILL.md) · [Install procedure]({base+WRAPPER}references/INSTALL.md) · [Exact lock]({base+LOCK})','',
           '| Module | Role | Purpose | Pinned entry |','|---|---|---|---|']
    def link(key):return f'[{key}](#{label.lower()}-{key})'
    for k,m in sorted(modules.items()):
        entry,=[f for f in m['files'].values() if f['path']==m['entry']]
        role='Supervisor' if k==manifest['supervisor'] else 'Object' if k in manifest['objects'] else 'Patron / procedure'
        lines.append(f'| {link(k)} | {role} | {roles[k]} | [Read source]({url(m,entry)}) |')
    for k,m in sorted(modules.items()):
        repo=m['repo']
        lines+=['',f'### {label} {k}','',roles[k],'',
                f'[Wrapper]({base+WRAPPER}SKILL.md) · [Register](#{label.lower()}-map) · [Repository]({GITHUB+repo}) · [Revision]({GITHUB+repo}/tree/{m["commit"]})','',
                ' · '.join(link(n) for n in sorted(modules) if n!=k),'',
                '<details>',f'<summary>Inspect all {len(m["files"])} registered files and SHA-256 digests</summary>','',
                '| Package file | Source revision | SHA-256 |','|---|---|---|']
        for name,f in sorted(m['files'].items()):
            sha=f.get('commit',m['commit'])
            lines.append(f'| [{name}]({url(m,f)}) | `{sha[:12]}` | `{f["sha256"]}` |')
        lines+=['','</details>','']
    return '\n'.join(lines)

if __name__=='__main__':
    readme=ROOT/'README.md'
    text=readme.read_text(encoding='utf8')
    snapshot=ROOT/'docs/mechanical-lock.json'
    assert hashlib.sha256(snapshot.read_bytes()).hexdigest()=='a496a51dad4817da042074d7dcb5de3e13bf13527ebd45afdf031e3513167d43'
    body=text.split(MARK)[0].rstrip()+'\n\n'+MARK+'\n\n'
    body+=render('Pantheon',json.loads((ROOT/LOCK).read_bytes()),'')+'\n'
    body+=render('Mechanical',json.loads(snapshot.read_bytes()),BASE)
    if '--check' in sys.argv:sys.exit(int(body!=text))
    readme.write_bytes(body.encode('utf8'))
