"""Run one isolated Linux trial. Observe semantic progress, preserve the whole attempt."""
import os, signal, shutil, subprocess, sys, time, json
from pathlib import Path
from materialize import ROOT
name, ticket = sys.argv[1:3]
if not ticket.isalnum() or name not in ('parking','ride-card'):raise SystemExit('invalid job')
out=ROOT/'runs'/ticket
if out.exists():raise SystemExit('use a fresh ticket')
os.environ.update(FALSE_BATTERY_HOME=str(ROOT/'battery'),PYTHONUTF8='1',PATH=str(ROOT/'runtime/bin')+os.pathsep+os.environ['PATH'])
start=progress=time.monotonic()
seen=set()
with (ROOT/'runs'/f'{ticket}.log').open('w') as log:
    proc=subprocess.Popen([sys.executable,'-B','-u',str(ROOT/'recovery/live.py'),*sys.argv[1:]],stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    try:
        while proc.poll() is None:
            now=time.monotonic()
            if out.exists():
                for p in [out/'run.json',out/'report/report.json',out/'report/part.json']:
                    if not p.is_file():continue
                    try:data=json.loads(p.read_bytes())
                    except (OSError,ValueError):continue
                    if not isinstance(data,dict): continue
                    current=set()
                    for field in ('accepted','jobs'):
                        items=data.get(field)
                        if not isinstance(items,dict): continue
                        for k,v in items.items():
                            if isinstance(v,dict) and v.get('current') and (
                                v.get('consumed') if field=='accepted' else v.get('decision')=='accept'):
                                current.add(field+':'+k)
                    healing=data.get('healing')
                    if isinstance(healing,dict) and isinstance(healing.get('ruled'),list):
                        current.update('repair:'+str(key) for key in healing['ruled'])
                    if isinstance(data.get('rows'),list):
                        current.update(p.name+':green:'+str((r.get('feature'),r.get('test')))
                                       for r in data['rows'] if isinstance(r,dict) and r.get('status')=='green')
                    if current-seen:
                        seen.update(current);progress=now
                        print(ticket,round(now-start,1),'distinct progress markers',len(seen),flush=True)
            if now-progress>95:
                print('STALLED',ticket,'no new obligations for 95 seconds',flush=True)
                break
            time.sleep(.5)
    finally:
        if proc.poll() is None:
            try:os.killpg(proc.pid,signal.SIGTERM)
            except ProcessLookupError:pass
            try:proc.wait(3)
            except subprocess.TimeoutExpired:pass
        try:os.killpg(proc.pid,signal.SIGKILL)
        except ProcessLookupError:pass
        proc.wait()
print('terminal',ticket,proc.returncode,round(time.monotonic()-start,2))
sys.exit(proc.returncode)
