"""Reconcile one local attempt. Run after launch, including an expected held candidate."""
from pathlib import Path
from collections import Counter
import json, sys, hashlib
from examiner import examine

def require(ok, reason):
    if not ok: raise ValueError(reason)

def verify(d, mode):
    def read(key):return json.loads((d/key).read_bytes())
    def files(folder):return {p.relative_to(d/folder).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted((d/folder).rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
    state=read('run.json')
    manifest=read('manifest.json')
    report=read('report/report.json')
    events=[json.loads(line) for line in (d/'events.jsonl').read_text().splitlines()]
    ops=Counter(e['op'] for e in events if e.get('phase')=='execute')
    result=dict(ticket=d.name,mode=mode,authority=manifest['authority'],seconds=events[-1]['elapsed'],
                executions=ops,summary=report['summary'],complete=state['complete'],tests=files('tests'))
    require(any(e['op']=='guard' for e in events),'unguarded')
    if mode!='clean':
        base=read('baseline.json')
        bad=read('counterexample.json')
        ruling=read('ruling.json')
        part=read('report/part.json')['rows']
        require(base['green'] and bad['summary']['red']==5 and ops['ariadne.audit'] and ops['horus.flash'],'missing fault route')
        require(result['tests']==ruling['prior']['tests']==ruling['now']['tests'],'test drift')
        require(len(part)==34 and set(ruling['keys'])=={r['key'] for r in bad['rows'] if r['status']=='red'},'survivor mismatch')
        result.update(before=base['summary'],fault=bad['summary'],ruling=ruling,partial=Counter(r['status'] for r in part))
        owners=[v['operator'] for k,v in state['owned'].items() if k.endswith('/own/Fee/fee.py')]
        verdicts=Counter((t['state']+'/'+t['verdict']) for t in report['tombstones'])
        expected=('codegen.emit','pending/open') if mode=='reject' else ('horus.flash','armed/clear')
        require(owners==[expected[0]] and verdicts=={expected[1]:5},'owner or tombstone mismatch')
        result.update(owner=owners[0],tombstones=verdicts)
        if mode=='reject':
            require(not state['complete'] and not (d/'delivered').exists() and not ops['horus.deliver'],'escaped')
            require(result['partial']['red'] and any('it turned red' in str(a.get('why')) for group in
                    state['healing']['attempts'].values() for a in group),'no rollback evidence')
            require(files('own')==ruling['prior']['own'],'rollback mismatch')
            return result
        require(result['partial']['green']==34 and files('own')==ruling['prior']['own'],'repair mismatch')
    delivery=read('delivery.json')
    require(state['complete'] and not state['deferred'] and not state.get('survivors') and report['green'],'partial')
    require(ops['horus.deliver']==1 and delivery['files']==files('own')==files('delivered'),'recipient mismatch')
    require(any(b['verdict']=='PASS' and b['run']==delivery['battery'] for b in state['false_battery'].values()),'battery mismatch')
    paths=[str((d/'delivered'/card).resolve()) for card in manifest['cards']]
    exam=examine(delivery['exam']['name'],paths)
    require(exam['evidence']==delivery['exam']['evidence'],'examiner replay changed')
    result.update(battery=delivery['battery'],exam=exam['counts'],files=delivery['files'],wire=delivery['wire'])
    return result

if __name__=='__main__':
    ticket,mode=sys.argv[1:]
    require(ticket.isalnum() and mode in ('clean','repair','reject'),'invalid invocation')
    print(json.dumps(verify(Path(__file__).resolve().parents[1]/'runs'/ticket,mode),indent=2))
