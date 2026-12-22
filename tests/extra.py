import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1])/'scripts'))
from convergence import advance
rail=json.loads((Path(sys.argv[1])/'references/pantheon-rail.json').read_bytes())
f={k:'1' for k in rail['recovery']['identity']}
f.update(node='megistus.code',promise='ordered independent copy',history=['mutating sort'])
def recovery(kind):
 ledger={}; events=[]
 def host(role,data):
  events.append(role)
  if role=='ada.checkpoint':
   return dict(data,program='p',move='fresh' if kind!='contradiction' else 'authority')
  if role=='horus.intervene':
   if kind=='interrupt':raise InterruptedError
   if kind=='changed':return dict(data,effect='changed_premise',result='new contract')
   return dict(data,effect='returned',result=lambda xs:sorted(xs))
  xs=[2,1,2]
  assert data['result'](xs)==[1,2,2] and xs==[2,1,2]
  return 'examined'
 def run(frame):return advance(rail,frame,ledger,host)
 if kind=='interrupt':
  try:run(f)
  except InterruptedError:pass
  else:raise AssertionError()
  ledger=json.loads(json.dumps(ledger))
  assert run(f)=='reconcile'
  assert run(dict(f,evidence_revision='2'))=='reconcile'
  assert len(events)==2
 else:
  assert run(f)==dict(contradiction='authority',changed='reopen',normal='examined')[kind]
  assert len(events)==dict(contradiction=1,changed=2,normal=3)[kind]
for kind in ('normal','contradiction','changed','interrupt'):recovery(kind)
print('ordinary return, authority hold, premise reopening and interrupted replay passed')
