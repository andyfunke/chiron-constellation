"""Create an offline searchable copy of a Relay audit, retaining original receipt IDs."""
from pathlib import Path
import json,sys,hashlib
from collections import defaultdict
from html import escape
from datetime import datetime,timezone
from verify import require

def utc(ms):
    return datetime.fromtimestamp(ms/1000,timezone.utc).isoformat(timespec='milliseconds').replace('+00:00','Z')

def build(d):
    sections=[]
    totals=0
    for job in json.loads((d/'receipts.json').read_bytes()):
        s=job['summary']
        key=s['ticket']
        require(key.isalnum(),'invalid ticket')
        groups=defaultdict(list)
        raw=d/(key+'.jsonl')
        if not raw.exists():raw=d.parent/key/'receipts/records.jsonl'
        prev=None
        for line in raw.read_bytes().splitlines():
            obj=json.loads(line)
            require(obj['prev']==prev,'receipt order')
            prev=hashlib.sha256(line).hexdigest()
            groups[obj['record']['exchange']].append(obj)
        require(prev==s['head'] and len(groups)==s['exchanges'],'receipt inventory')
        sent={r['exchange']:r for r in job['dispatch']}
        sections.append('<h2>'+key+' · '+str(len(sent))+' dispatches · '+str(s['contracts'])+' judgments</h2>')
        for eid,rows in sorted(groups.items(),key=lambda x:min(i['record']['at_ms'] for i in x[1])):
            r=rows[0]['record']
            occ=r['occurrence']
            action=sent.get(eid,{})
            name=action.get('operator') or occ.get('operator') or eid
            verdicts=[i['record']['verdict'] for i in rows]
            totals+=len(rows)
            badge='FAIL' if 'FAIL' in verdicts else 'HOLD' if 'HOLD' in verdicts else 'PASS'
            desc=' · '.join(str(a) for a in [key,utc(max(i['record']['at_ms'] for i in rows)),name,occ.get('scope'),occ.get('phase'),r['giver']+' → '+r['taker'],action.get('outcome')] if a)
            content=[f'<details><summary><b class="{badge}">{badge}</b> {escape(desc)}</summary><p>{escape(eid)}</p>']
            if action:
                content.append('<p>Sent '+utc(action['start']*1000)+' · End '+utc(action['end']*1000)+' · R.bound '+escape(str(action['bound']))+'</p>')
            for item in rows:
                v=item['record']
                content.append('<div><b class="'+v['verdict']+'">'+v['verdict']+'</b> '+escape(v['name']+' · '+str(v.get('reason') or v['basis']))+'<br><small>'+escape(item['key'])+'</small></div>')
            sections.append(''.join(content)+'</details>')
    page="""<!doctype html><html lang=en><meta charset=utf-8><title>Horus | Relay audit</title>
<style>body{margin:auto;max-width:1180px;padding:30px;font:16px/1.5 system-ui;color:#20353b;background:#f4f6f4}header{position:sticky;top:0;background:#f4f6f4;padding:12px 0}input{width:65%;padding:12px;font:inherit}details{background:white;margin:4px;padding:10px;border-left:3px solid #b4cac5;overflow-wrap:anywhere}summary{cursor:pointer}div{border-top:1px solid #ddd;padding:6px}small{font-family:monospace;color:#546270}.HOLD{color:#865413}.FAIL{color:#ac3234}.PASS{color:#106453}b{display:inline-block;width:56px}</style>
<h1>Horus / Relay</h1><p>Recorded exchanges ordered by receipt time in UTC. Expand a row to inspect its judgments and original keys. Badges show the most severe judgment in that exchange. HOLD includes rule-only work. Results describe a recorded run.</p>
<header><input id=q placeholder="Search an operator, ticket, contract, reason or receipt key"> <output id=n></output></header>"""
    page+=''.join(sections)+"""<script>const q=document.querySelector('#q'),n=document.querySelector('#n'),rows=[...document.querySelectorAll('details')].map(e=>[e,e.textContent.toLowerCase()]);q.oninput=()=>{let count=0;for(const [e,text] of rows){e.hidden=!text.includes(q.value.toLowerCase());if(!e.hidden)count++}n.textContent=count+' of '+rows.length+' exchanges'};q.oninput()</script></html>"""
    (d/'Horus.html').write_text(page,encoding='utf8')
    print(totals,'judgments')
if __name__=='__main__':
    require(sys.argv[1].isalnum(),'bad job')
    build(Path(__file__).resolve().parents[1]/'runs'/sys.argv[1])
