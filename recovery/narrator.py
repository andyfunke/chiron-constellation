"""Read a completed job from disk. Never dispatch an operator or modify its verdict."""
from collections import Counter,defaultdict
from pathlib import Path
from datetime import datetime,timezone
import json,sys
from relay_audit import root,audit,require

def stamp(ms):
    return datetime.fromtimestamp(ms/1000,timezone.utc).isoformat(timespec='milliseconds').replace('+00:00','Z')
def safe(s):
    return ' '.join(str(s).split()).replace('|','&#124;').replace('<','&lt;').replace('>','&gt;')

def narrate(d):
    source=audit(d)
    dispatch={r['exchange']:r for r in source['dispatch']}
    require(len(dispatch)==len(source['dispatch']),'duplicate ticket and phase')
    groups=defaultdict(list)
    for line in (d/'receipts/records.jsonl').read_bytes().splitlines():
        r=json.loads(line)['record']
        groups[r['exchange']].append(r)
    events=[]
    for eid,rows in groups.items():
        r=next((v for v in rows if v['name']=='R.run'),rows[0])
        ran=r.get('ran',{})
        occ=r['occurrence']
        sent=dispatch.get(eid)
        start=int(1000*sent['start']) if sent else ran.get('start_ms')
        end=int(1000*sent['end']) if sent else ran.get('end_ms')
        at=max(v['at_ms'] for v in rows)
        name=(sent or {}).get('operator') or occ.get('operator') or ran.get('patron') or eid
        where=' / '.join(str(x) for x in (occ.get('scope'),occ.get('phase')) if x)
        action=f"{r['giver']} → {r['taker']} · {name} · {where}"
        if sent: events.append((start,0,'Sent',action,eid))
        counts=Counter(v['verdict'] for v in rows)
        verdict=' · '.join(f'{k} {n}' for k,n in counts.items())
        errors=[v['name']+' '+str(v['reason'])[:180] for v in rows if v['verdict']=='FAIL']
        if sent:
            outcome=sent['outcome']+' · R.bound '+str(sent['bound'])
            events.append((end,1,outcome,action,eid))
        else:
            verdict=(ran.get('mode','record')+' · '+str(ran.get('outcome','recorded'))+' · '+verdict)
        events.append((at,2,verdict,action+(' · '+' / '.join(errors) if errors else ''),eid))
    require(set(dispatch)<=groups.keys(),'dispatch without receipt')
    out=['# Horus · '+d.name,'','UTC, ordered by recorded time. Sent and returned use the host ledger. Contract counts use the final receipt time for that exchange. Rule and nested records may have no separate dispatch. HOLD means a judgment remains unverified. A returned call can still fail qualification.','',
         '| UTC | Event or judgment | Handoff and operation | Exchange |','|---|---|---|---|']
    for ms,_,status,action,eid in sorted(events,key=lambda e:e[:2]):
        out.append(f'| {stamp(ms)} | {safe(status)} | {safe(action)} | {safe(eid)} |')
    state=json.loads((d/'run.json').read_bytes())
    out+=['','## Final state','',f"Complete = {state['complete']}. Delivery record present = {(d/'delivery.json').is_file()}.",'','## Held judgments','']
    out += [f'- {count} × {safe(reason)}' for reason,count in source['summary']['hold_reasons'].items()]
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    prefix=sys.argv[1]
    require(prefix.isalnum(),'invalid prefix')
    folder=root/prefix
    for name in json.loads((folder/'complete.json').read_bytes())['tickets']:
        require(name.isalnum() and name.startswith(prefix),'wrong run')
        (folder/(name+'.md')).write_text(narrate(root/name),encoding='utf8')
