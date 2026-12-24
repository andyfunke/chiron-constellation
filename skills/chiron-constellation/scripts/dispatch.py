"""Chiron package verification and host dispatch. Never import a mutable Legis checkout."""
import argparse
import hashlib
import json
import queue
import re
import sys
import threading
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
REF = SKILL / 'references'
DOCTRINE = SKILL / 'doctrine'


def standing_rules(template):
    """The doctrine folder, checked against the hashes this package pins."""
    path = DOCTRINE/'index.json'
    raw = path.read_bytes() if path.is_file() else b''
    if hashlib.sha256(raw).hexdigest() != template['doctrine_sha256']:
        raise ValueError('missing or changed doctrine file index.json')
    index = json.loads(raw)
    files = {}
    for name, sha in index['files'].items():
        path = DOCTRINE/name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            raise ValueError('missing or changed doctrine file ' + name)
        files[name] = dict(path=str(path), sha256=sha)
    return dict(files=files, default=index['default'], operators=index['operators'])


def verify(package):
    """package contains references/patrons materialized from the locked repositories."""
    template = json.loads((REF/'universe-template.json').read_bytes())
    index = json.loads((REF/'compendium-index.json').read_bytes())
    raw = (REF/'constellation-lock.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != template['source_register_sha256']:
        raise ValueError('changed source register')
    if hashlib.sha256((REF/'pantheon-rail.json').read_bytes()).hexdigest() != template['rail_sha256']:
        raise ValueError('changed routing contracts')
    standing_rules(template)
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


def bind(package, manifest, workspace, actors, **host):
    """Bind verified Horus and Legis to host-provided operator callables.

    host passes Run's duties through: resume, reconcile, settings, binding, record, tools,
    slices (the folder Legis's slices.py admit wrote).
    """
    modules = verify(package)
    rules = standing_rules(json.loads((REF/'universe-template.json').read_bytes()))
    patrons = Path(package)/'references/patrons'
    path = patrons/'horus/scripts/legis_host.py'
    scope = {'__file__':str(path), '__name__':'chiron_horus'}
    exec(compile(path.read_bytes(),str(path),'exec'),scope)
    bindings = dict(actors)

    def invoke(actor, code, frame):
        if actor=='chiron-constellation':
            frame['procedure'] = str(SKILL/'SKILL.md')
        elif actor in modules:
            # Horus already cut the procedure to this operator; do not hand back the whole file.
            if 'doctrine' not in frame:
                frame['procedure'] = str(Path(package)/modules[actor]['entry'])
            frame['commit'] = modules[actor]['commit']
        if not callable(bindings.get(actor)):
            raise scope['Hold']('unbound recipient '+actor)
        return bindings[actor](code,frame)

    return scope['Run'](patrons,manifest,workspace,invoke,standing_rules=rules,**host)


def execute(package, manifest, workspace, actors, capacity=None, **host):
    run = bind(package,manifest,workspace,actors,**host)
    return run.resume(capacity) if host.get('resume') else run.run(capacity)


class Line:
    """JSON lines to a connected agent host. Each message has an id, so steps can overlap.

    out  {id, actor, code, frame}        in  {id, reply, records?} | {id, activity} | {id, limit}
                                             | {id, busy}  (one request at a time; not started)
    out  {id, tools_for, code}           in  {id, tools}
    """

    def __init__(self, session, patience=30, source=None, sink=None):
        self.session = Path(session).resolve()
        self.patience = patience
        self.source, self.sink = source or sys.stdin, sink or sys.stdout
        self.lock = threading.Lock()
        self.waiting, self.count, self.closed = {}, 0, False
        self.run = None
        threading.Thread(target=self.listen, daemon=True).start()

    def listen(self):
        for line in self.source:
            try:
                message = json.loads(line)
                inbox = self.waiting.get(message['id'])
            except (ValueError, KeyError, TypeError):
                print('ignored line from the host', file=sys.stderr)
                continue
            if inbox:
                inbox.put(message)
        with self.lock:
            self.closed = True
            for inbox in self.waiting.values():
                inbox.put(None)

    def send(self, message):
        with self.lock:
            self.count += 1
            inbox = self.waiting[self.count] = queue.Queue()
            if self.closed:
                inbox.put(None)
            self.sink.write(json.dumps(dict(message, id=self.count)) + '\n')
            self.sink.flush()
        return inbox

    def errors(self):
        return self.run.send.__globals__

    def act(self, actor, code, frame):
        if frame['phase'] == 'execute':
            frame['selection'] = frame.pop('read_instruction')()
        activity = frame.pop('activity', lambda kind='token': None)
        # Functions cannot cross the line; references are files named by sha256.
        frame = {k: v for k, v in frame.items() if not callable(v)}
        frame['reference_store'] = str(self.session/'refs')
        inbox = self.send(dict(actor=actor, code=code, frame=frame))
        while True:
            message = inbox.get()
            if message is None:
                raise self.errors()['Uncertain']('the host channel closed in ' + code)
            if 'activity' in message:
                activity(message['activity'])
            elif 'busy' in message:
                raise self.errors()['Busy']()
            elif 'limit' in message:
                raise self.errors()['RateLimit'](**message['limit'])
            else:
                for reference, body in message.get('records', {}).items():
                    self.keep(reference, body)
                return message.get('reply')

    def tools(self, actor, code):
        try:
            message = self.send(dict(tools_for=actor, code=code)).get(timeout=self.patience)
        except queue.Empty:
            return None
        return message and message.get('tools')

    def path(self, reference):
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,127}', reference):
            raise self.errors()['Hold']('bad record name')
        return self.session/'records'/reference

    def keep(self, reference, body):
        """Store a record the host sent on the line. A record is written once."""
        path, raw = self.path(reference), json.dumps(body, sort_keys=True).encode()
        path.parent.mkdir(exist_ok=True)
        try:
            with path.open('xb') as handle:
                handle.write(raw)
        except FileExistsError:
            if path.read_bytes() != raw:
                raise self.errors()['Hold']('record rewritten: ' + reference) from None

    def record(self, reference):
        path = self.path(reference)
        if not path.is_file():
            return None
        raw = path.read_bytes()
        return dict(sha256=hashlib.sha256(raw).hexdigest(), bytes=raw)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('package', type=Path)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('workspace', type=Path)
    parser.add_argument('--capacity', type=int,
                        help='the most steps the host can run at once; unstated, the swarm '
                             'starts at 4 and scales up')
    parser.add_argument('--stall-seconds', type=float, default=30,
                        help='silence that marks a worker stalled')
    parser.add_argument('--tool-deadline', type=float, default=600,
                        help='longest tool or test run in a step that has a shell')
    parser.add_argument('--slices', type=Path,
                        help='keyed specification pieces written by Legis slices.py admit')
    parser.add_argument('--parallax-dir', type=Path,
                        help='trusted, host-only directory of ticket.json evidence snapshots')
    args = parser.parse_args(argv)
    names = set(verify(args.package)) | {'chiron-constellation', 'bound reader',
                                         'independent examiner', 'bound runner'}
    line = Line(args.workspace, patience=args.stall_seconds)
    actors = {n: (lambda code, frame, n=n: line.act(n, code, frame)) for n in names}
    run = line.run = bind(args.package, json.loads(args.manifest.read_bytes()), args.workspace,
                          actors, record=line.record, tools=line.tools, slices=args.slices,
                          settings=dict(stall_seconds=args.stall_seconds))
    if args.parallax_dir is not None:
        evidence_dir = args.parallax_dir.resolve(strict=True)
        if not evidence_dir.is_dir():
            parser.error('--parallax-dir must be a directory')

        def evidence(ticket, revision):
            if not re.fullmatch(r'[a-f0-9]{32}', ticket):
                raise ValueError('bad evidence ticket')
            path = evidence_dir / (ticket + '.json')
            if path.is_symlink():
                raise ValueError('symlink evidence')
            try:
                return json.loads(path.read_bytes())
            except FileNotFoundError:
                return None

        run.binding.setdefault('ada.checkpoint', {})['parallax'] = evidence
    for op in run.settings['shell_operators']:
        run.binding.setdefault(op, {})['deadline'] = args.tool_deadline
    try:
        result = run.run(args.capacity)
    except RuntimeError as error:
        print(json.dumps(dict(held=str(error))), flush=True)
        return 1
    print(json.dumps(dict(admissions=result)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
