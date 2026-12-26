"""Count timestamped Horus exchanges separately from contract judgments and application effects."""
from collections import Counter,defaultdict
from pathlib import Path
import json,sys,hashlib
from verify import require
root=Path(__file__).resolve().parents[1]/'runs'
def sha(b):return hashlib.sha256(b).hexdigest()
def audit(d):
    state=json.loads((d/'run.json').read_bytes())
    entries=state['ledger']
    groups=defaultdict(dict)
    prev=None
    for line in (d/'receipts/records.jsonl').read_bytes().splitlines():
        obj=json.loads(line)
        r=obj['record']
        require(obj['prev']==prev and obj['key']==sha(json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'chain mismatch')
        prev=sha(line)
        require(r['occurrence']['run']==d.name and r['name'] not in groups[r['exchange']],'wrong run or duplicate contract')
        groups[r['exchange']][r['name']]=r
    dispatches=[]
    for entry in entries:
        ticket,phase=entry['ticket'],entry['phase']
        key=ticket+'/'+phase
        g=groups.get(key,{})
        r=g.get('R.run',{})
        ran=r.get('ran',{})
        refs=r.get('refs',{})
        def blob(label):
            id=refs.get(label)
            if not id:return None
            p=d/'refs'/id
            if not p.is_file() or sha(p.read_bytes())!=id:return None
            return json.loads(p.read_bytes())
        request,reply=blob('request'),blob('reply')
        matched=(r.get('occurrence',{}).get('ticket')==ticket and r['occurrence']['phase']==phase and r.get('taker')==entry['actor'])
        times=all(isinstance(v,(int,float)) for v in [entry.get('start'),entry.get('end'),r.get('at_ms'),ran.get('start_ms'),ran.get('end_ms')])
        times=times and entry['start']<=entry['end'] and ran['start_ms']<=ran['end_ms']
        dispatches.append(dict(exchange=key,actor=entry['actor'],operator=entry['operator'],matched=matched,timed=times,
            start=entry.get('start'),end=entry.get('end'),receipt_ms=r.get('at_ms'),outcome=ran.get('outcome'),
            bound=g.get('R.bound',{}).get('verdict'),request=bool(request and request.get('ticket')==ticket),
            reply=bool(reply and reply.get('ticket')==ticket and reply.get('consumed') is True and reply.get('evidence')),
            request_sha=refs.get('request'),reply_sha=refs.get('reply')))
    allrows=[r for g in groups.values() for r in g.values()]
    summary=dict(ticket=d.name,dispatches=len(entries),distinct=len(set(x['exchange'] for x in dispatches)),
      **{k:sum(bool(x[k]) for x in dispatches) for k in ('matched','timed','request','reply')},
      outcomes=Counter(x['outcome'] for x in dispatches),bound=Counter(x['bound'] for x in dispatches),
      exchanges=len(groups),contracts=len(allrows),timestamped=sum(isinstance(r.get('at_ms'),int) for r in allrows),
      verdicts=Counter(r['verdict'] for r in allrows),holds=Counter(r['name'] for r in allrows if r['verdict']=='HOLD'),
      hold_reasons=Counter(str(r['reason'])[:100] for r in allrows if r['verdict']=='HOLD'),
      fails=Counter(r['name'] for r in allrows if r['verdict']=='FAIL'),head=prev)
    return dict(summary=summary,dispatch=dispatches)
if __name__=='__main__':
    prefix=sys.argv[1]
    require(prefix.isalnum(),'invalid prefix')
    d=root/prefix
    result=[]
    for key in json.loads((d/'complete.json').read_bytes())['tickets']:
        require(key.isalnum() and key.startswith(prefix),'wrong ticket')
        result.append(audit(root/key))
        print(json.dumps(result[-1]['summary']))
    (d/'receipts.json').write_text(json.dumps(result,indent=2))
