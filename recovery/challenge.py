"""Exercise the named cap regression only. An unsupported survivor must hold."""
import hashlib, json

def respond(host,op,frame):
    need=host.run.need
    need(frame['scope']=='card:Fee','unrecognized owner')
    path=host.work/'own/Fee/fee.py'
    base,files=host.proofs['challenge']
    before={r['key']:r for r in base['rows'] if r.get('key')}
    current=host.files()
    need(current['tests']==files['tests'],'frozen tests changed')
    data=path.read_bytes()
    repair=data.replace(b'min(charge, 2001)',b'min(charge, 2000)')
    need(data!=repair and hashlib.sha256(repair).hexdigest()==files['own']['Fee/fee.py'],
         'delta exceeds the cap or has already landed')
    if op=='ariadne.audit':
        packet=frame['survivor']
        if 'sha256' in packet: packet=frame['read_reference'](packet)
        group=packet['rows']
        rows=[r for r in host.proofs['report']['rows'] if r['status']!='green']
        need(group and all(r in rows or (r['status']=='seen' and r['feature']=='Fee'
             and 'fee_cents(1000)' in r['error'] and '2001' in r['error']) for r in group),'unexpected survivor')
        need(rows and all(r['status']=='red' and r['offender']['key']=='fee.py::fee_cents'
             and before[r['key']]['status']=='green' and before[r['key']]['test']==r['test']
             and '2001' in r['error'] and '2000' in r['error'] for r in rows),'unsupported survivor')
        need('result = min(charge, 2000)' in host.text,'no cap authority')
        evidence=dict(cause='Regression (Direct)',owner='Fee',node='fee.py::fee_cents',
            why='R05.1 cap changed from 2000 to 2001 at the failing function. Identical tests passed before the single edit.',
            prior=files,now=current,keys=[r['key'] for r in rows])
        with host.loglock:
            (host.work/'ruling.json').write_text(json.dumps(evidence,indent=2))
        host.event('survivor_ruling',**evidence)
        return evidence
    ruling=frame.get('ruling',{})
    if 'sha256' in ruling: ruling=frame['read_reference'](ruling)
    need(ruling.get('cause')=='Regression (Direct)','challenge requires survivor review')
    candidate=host.work/(frame['ticket']+'.py')
    import sys
    if '--bad-repair' in sys.argv:
        # Fix the cap but regress the block price. The partial rerun must reject it.
        repair=repair.replace(b'150 *',b'151 *')
        need(b'151 *' in repair,'mutation missing')
    candidate.write_bytes(repair)
    host.event('candidate',digest=hashlib.sha256(repair).hexdigest())
    return dict(files={str(path):str(candidate)})
