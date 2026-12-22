"""Chiron package verification and host dispatch. Never import a mutable Legis checkout."""
import hashlib
import json
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
REF = SKILL / 'references'


def verify(package):
    """package contains references/patrons materialized from the locked repositories."""
    template = json.loads((REF/'universe-template.json').read_bytes())
    index = json.loads((REF/'compendium-index.json').read_bytes())
    raw = (REF/'constellation-lock.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != template['source_register_sha256']:
        raise ValueError('changed source register')
    if hashlib.sha256((REF/'pantheon-rail.json').read_bytes()).hexdigest() != template['rail_sha256']:
        raise ValueError('changed routing contracts')
    modules = json.loads(raw)['skills']
    if modules.keys() != template['bindings'].keys() or modules.keys() != index['modules'].keys():
        raise ValueError('inconsistent installation')
    body = bytearray((REF/'INSTALL.md').read_text().split('```text\n')[1].split('```')[0].encode()+b'\n')
    seen = set()
    for name, mod in modules.items():
        binding = template['bindings'][name]
        for row in (binding,index['modules'][name]):
            if any(row[k]!=mod[k] for k in ('entry','repo','commit')):
                raise ValueError(name)
        for relative, item in mod['files'].items():
            data = (Path(package)/item['path']).read_bytes()
            sha = hashlib.sha256(data).hexdigest()
            if sha != item['sha256'] or len(data) != item['bytes']:
                raise ValueError('changed package member '+item['path'])
            if item['path']==binding['entry'] and sha!=binding['entry_sha256']:
                raise ValueError('changed entry '+name)
            if not relative.endswith(('.md','.json','.tsv')):
                if index['modules'][name]['objects'][relative]['sha256']!=sha:
                    raise ValueError('object mismatch')
                continue
            if index['modules'][name]['documents'][relative]['block']!=sha:
                raise ValueError('document mismatch')
            if sha in seen:
                continue
            seen.add(sha)
            repo = item.get('repo',mod['repo'])
            commit = item.get('commit',mod['commit'])
            body.extend((f"\n\n## {name} / {relative}\nSource: {repo}@{commit} {item['repository_path']}"
                         f"\nSHA256: {sha}\nExact literal begins:\n\n").encode())
            block = index['blocks'][sha]
            if (block['offset'], block['length']) != (len(body),len(data)):
                raise ValueError('compendium offset')
            body.extend(data)
    digest = hashlib.sha256(body).hexdigest()
    if not digest == template['compendium_sha256'] == index['compendium_sha256']:
        raise ValueError('compendium digest')
    return modules


def bind(package, manifest, workspace, actors):
    """Bind verified Horus and Legis to host-provided operator callables."""
    modules = verify(package)
    patrons = Path(package)/'references/patrons'
    path = patrons/'horus/scripts/legis_host.py'
    scope = {'__file__':str(path), '__name__':'chiron_horus'}
    exec(compile(path.read_bytes(),str(path),'exec'),scope)
    bindings = dict(actors)

    def invoke(actor, code, frame):
        if actor=='chiron-constellation':
            frame['procedure'] = str(SKILL/'SKILL.md')
        elif actor in modules:
            frame['procedure'] = str(Path(package)/modules[actor]['entry'])
            frame['commit'] = modules[actor]['commit']
        if not callable(bindings.get(actor)):
            raise scope['Hold']('unbound recipient '+actor)
        return bindings[actor](code,frame)

    return scope['Run'](patrons,manifest,workspace,invoke)


def execute(package, manifest, workspace, actors, capacity=1):
    return bind(package,manifest,workspace,actors).run(capacity)


def exchange(code, frame):
    """Single-flight JSON line protocol for a connected agent host."""
    if frame['phase']=='execute':
        frame['selection']=frame.pop('read_instruction')()
    print(json.dumps(dict(code=code,frame=frame)),flush=True)
    return json.loads(input())


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('package', type=Path)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('workspace', type=Path)
    args=parser.parse_args()
    names=set(verify(args.package)) | {'chiron-constellation','bound reader','independent examiner'}
    result=execute(args.package,json.loads(args.manifest.read_bytes()),args.workspace,
                   dict.fromkeys(names, exchange))
    print(json.dumps(dict(admissions=result)))
