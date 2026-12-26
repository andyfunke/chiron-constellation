"""A five-minute local commissioning job. No new model, network or package installation."""
import json, sys, subprocess, time, uuid
from pathlib import Path
from verify import verify, require

root=Path(__file__).resolve().parents[1]
cases=[('parking','clean',[]),('ride-card','clean',[]),
       ('parking','reject',['--break-cap','--bad-repair']),
       ('parking','repair',['--break-cap'])]
if __name__=='__main__':
    prefix=sys.argv[1] if len(sys.argv)>1 else 'relay'+uuid.uuid4().hex[:8]
    require(prefix.isalnum(),'alphanumeric prefix required')
    path=root/'runs'/prefix
    path.mkdir()
    start=time.monotonic()
    results=[]
    for i,(name,mode,args) in enumerate(cases,1):
        ticket=prefix+str(i)
        require(time.monotonic()-start<300,'five minute target reached, no additional stage started')
        require(not (root/'runs'/ticket).exists(),'use a fresh prefix')
        print('START',ticket,name,mode,flush=True)
        run=subprocess.run([sys.executable,'-B','recovery/launch.py',name,ticket,*args],cwd=root)
        require(run.returncode==(1 if mode=='reject' else 0),f'unexpected process result for {ticket}')
        result=verify(root/'runs'/ticket,mode)
        require(result['summary']['green']==(174 if name=='ride-card' else 71 if mode=='reject' else 76),'inventory changed')
        if mode in ('repair','reject'):
            require(result['tests']==results[0]['tests'],'different frozen tests')
            require(result['ruling']['prior']['own']==results[0]['files'],'different starting program')
        if mode=='repair': require(result['files']==results[0]['files'],'final output differs')
        results.append(result)
        (path/'stages.json').write_text(json.dumps(results,indent=2))
        print('VERIFIED',ticket,round(time.monotonic()-start,2),flush=True)
    require(len({r['battery'] for r in results if 'battery' in r})==3,'reused battery run')
    elapsed=round(time.monotonic()-start,2)
    (path/'complete.json').write_text(json.dumps(dict(seconds=elapsed,tickets=[r['ticket'] for r in results])))
    print('COMPLETE',prefix,elapsed,flush=True)
