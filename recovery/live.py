"""Local end-to-end host for the two published, row-complete Python commissions.
All actor decisions are deterministic and scoped to this finite rail. Unbound work holds.
"""
import hashlib, json, os, re, subprocess, sys, time, shutil, uuid, threading, traceback
from pathlib import Path
from materialize import dispatch, pkg, ROOT
from engine_adapter import execute

from examiner import examine
pat=pkg/'references/patrons'
scripts=pat/'legis/scripts'
sys.path[:0]=[str(scripts),str(pat/'testgen'),str(pat/'archimedes')]
import slices
def sha(data): return hashlib.sha256(data).hexdigest()
def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,sort_keys=True,indent=2,default=str))
def read(p): return json.loads(Path(p).read_bytes())
def require(ok,why):
    if not ok: raise ValueError(why)
def inventory(folder):
    return {str(p.relative_to(folder)):sha(p.read_bytes()) for p in sorted(folder.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}

class Host:
    def __init__(self,name,work,guard):
        self.name,self.work=name,work
        self.loglock=threading.Lock()
        self.start=time.monotonic()
        self.spec=ROOT/'tests/rows'/(name+'.md')
        self.text=self.spec.read_text(encoding='utf8')
        self.digest=sha(self.spec.read_bytes())
        self.man=slices.manifest(self.text,'constellation',authority=self.digest,execution=work.name)
        self.cards=self.man['cards']
        self.modules={c:re.search(r'^\| '+c+r' \| (\w+\.py) \|',self.text,re.M)[1] for c in self.cards}
        self.paths=[str(work/'own'/c) for c in self.cards]
        self.ports=[s for s in self.text.split('## Ports')[1].splitlines() if s.startswith('| ') and '`' in s]
        self.proofs={}
        self.frozen={}
        self.delivered=None
        self.guard=guard
        work.mkdir(parents=True)
        for p in self.paths: Path(p).mkdir(parents=True)
        self.gen=slices.admit(self.text,work/'ast','constellation')
        write(work/'manifest.json',self.man)
        self.event('genesis',gaps=self.gen['gaps'],cards=self.cards)
        require(not self.gen['gaps'],self.gen['gaps'])
        mods=dispatch.verify(pkg)
        actors={a:self.actor(a) for a in [*mods,'chiron-constellation','bound runner','independent examiner','bound reader']}
        self.run=dispatch.bind(pkg,self.man,work,actors,record=self.record,tools=self.tools,
            settings=dict(stall_seconds=65),snapshot=lambda f:sha(json.dumps(self.files(),sort_keys=True).encode()))
        if guard:
            from guard import Guard, PINNED_LEGIS_HOST_SHA256
            base=sha((pat/'horus/scripts/legis_host.py').read_bytes())
            require(base==PINNED_LEGIS_HOST_SHA256,'wrong Horus base')
            self.run.__class__=type('GuardedRun',(Guard,type(self.run)),{})
            self.event('guard',base=base,digest=sha((ROOT/'recovery/guard.py').read_bytes()))
    def tools(self,actor,op):
        return ['Read','Write','Bash'] if op in self.run.settings['shell_operators'] else ['Read','Write']
    def event(self,op,**more):
        with self.loglock:
            row=dict(elapsed=round(time.monotonic()-self.start,3),op=op,**more)
            with (self.work/'events.jsonl').open('a') as f: print(json.dumps(row,default=str),file=f)
            print(row,flush=True)
    def save(self,key,value):
        p=self.work/'records'/key
        if p.exists():require(read(p)==value,'changed record '+key)
        else:write(p,value)
        return key
    def record(self,key):
        p=self.work/'records'/key
        if not p.is_file():return None
        raw=p.read_bytes()
        return dict(bytes=raw,sha256=sha(raw))
    def files(self):return {k:inventory(self.work/k) for k in ['own','tests']}
    def wire(self,paths):
        cmd=("from duration import billable_minutes as a;from fee import fee_cents as b;print([(a(*v),b(a(*v))) for v in [(0,10),(600,611),(1439,30),(600,700)]])" if self.name=='parking'
             else "from card import top_up,ride,rides;from fare import fare;print([top_up(500),ride(fare(3)),rides(),ride(fare(1)),rides()])")
        expected="[(0, 0), (11, 150), (31, 300), (100, 600)]" if self.name=='parking' else "[500, 260, 1, 140, 2]"
        p=subprocess.run([sys.executable,'-I','-B','-c','import sys;sys.path[:0]='+repr(paths)+';'+cmd],text=True,capture_output=True,timeout=10)
        require(p.returncode==0 and p.stdout.strip()==expected,(p.stdout,p.stderr,expected))
        return dict(command=cmd,received=p.stdout.strip(),expected=expected)
    def actor(self,actor):
        def act(op,f):
            ticket=f['ticket']; phase=f['phase']; scope=f.get('scope','')
            name=scope.partition(':')[2] or 'ROOT'
            self.event(op,phase=phase,scope=scope,tool=f.get('tool'),ticket=ticket)
            if phase=='execute': f['read_instruction']()
            if f.get('standing_rules'):Path(f['standing_rules']).read_bytes()
            if f.get('doctrine'):Path(f['procedure']).read_bytes()
            if f.get('revision')!=self.digest:raise ValueError('wrong revision')
            who=actor+'/'+op
            record=lambda kind,data,gate=None:self.save(ticket+'-'+kind+'-'+str(gate),dict(kind=kind,actor=who,
                ticket=ticket,revision=self.digest,gate=gate,verdict='PASS',evidence=data))
            reply=dict(ticket=ticket,actor=who,revision=self.digest)
            if f.get('agent'):reply['agent']=f['agent']['id']
            if actor=='lovelace':
                require(phase in ('select','review','admit'),'unknown decision')
                if phase=='review':
                    result=f['result']
                    require(result.get('current') and result.get('consumed') and result.get('evidence') and not result.get('error'),'unsettled return')
                if op=='ada.checkpoint' and f.get('operator')=='horus.deliver':require('exam' in self.proofs,'missing examination')
                value=dict(bound=ticket,phase=phase,continuation=f['address'],revision=self.digest)
                reply.update(decision='dispatch' if phase=='select' else 'accept',imminent=f['output'],epochal=f.get('job') or 'qualification')
            elif f.get('tool'):
                data=execute(f,own_dir=self.work/'own'/name,spec=self.run.spec_file(),language='python',paths=self.paths,
                        tests_dir=self.work/'tests'/name,active=f['activity'],stop=lambda:False,timeout=45)
                reply.update(data);value=data.get('value')
                if data.get('error'):self.event('engine-error',error=data['error'])
            elif op=='chiron.install':
                value={n:m['commit'] for n,m in dispatch.verify(pkg).items()}
            elif op=='horus.admit':
                require(sha(self.spec.read_bytes())==self.digest and self.run.packets,'source binding missing')
                value=dict(sha=self.digest,scope=self.cards,endpoint='local delivered Python modules')
            elif op=='horus.port_contract':
                require(len(self.ports)==2 and all(any('| '+c+' |' in x for x in self.ports) for c in self.cards),'port coverage')
                value=self.ports
            elif op=='horus.epochs':
                require(set(self.cards)<=set(self.run.packets),'unknown card');value=self.man
            elif op=='horus.swarm_dispatch':
                require(name in self.cards,'bad card');value=dict(owner=name,slice=self.run.packets[name][0],job=f['job'])
            elif op in ('horus.epoch_join','horus.epoch_qualify'):
                path=self.work/'own'/name/self.modules[name]
                compile(path.read_bytes(),str(path),'exec')
                require(self.run.state['born'][scope]['files'] and not self.run.state['born'][scope]['open'],'missing frozen tests')
                value=dict(module=sha(path.read_bytes()),tests=inventory(self.work/'tests'/name),scope='syntax and frozen inventory')
            elif op=='horus.wire':
                value=self.wire(self.paths);reply['files']=[];self.proofs['wire']=value
            elif op=='horus.swarm_collect':
                value={c:inventory(Path(p)) for c,p in zip(self.cards,self.paths)}
                require(all(value.values()) and 'wire' in self.proofs,'incomplete assembly')
            elif op=='horus.settle':
                def resolve(v):
                    return f['read_reference'](v) if isinstance(v,dict) and 'sha256' in v else v
                residuals=resolve(f.get('residuals'))
                value=dict(cut=list(resolve(f.get('cut',{}))),open=self.run.open_findings(),residuals=residuals)
            elif op=='horus.run_suite':
                from native_report import report
                body=report(f,self.work,self.man,self.modules,self.paths)
                if '--break-cap' in sys.argv and 'challenge' not in self.proofs:
                    require(self.guard and self.name=='parking' and body['green'],'missing baseline')
                    path=self.work/'own/Fee/fee.py'
                    raw=path.read_bytes()
                    require(raw.count(b'min(charge, 2000)')==1,'unknown cap')
                    self.proofs['challenge']=(body,self.files())
                    write(self.work/'baseline.json',body)
                    path.write_bytes(raw.replace(b'min(charge, 2000)',b'min(charge, 2001)'))
                    self.event('challenge',before=sha(raw),after=sha(path.read_bytes()))
                    body=report(f,self.work,self.man,self.modules,self.paths)
                    write(self.work/'counterexample.json',body)
                    require(not body['green'],'cap mutation escaped')
                value=self.save(ticket+'-report',body);reply['report']=value
                self.event('report',summary=body.get('summary'),green=body.get('green'))
                if not f.get('only'):self.proofs['report']=body
            elif op in ('ariadne.audit','horus.flash') and 'challenge' in self.proofs:
                from challenge import respond
                value=respond(self,op,f)
                reply.update(value)
            elif op=='megistus.gates':
                checks=self.judge()
                reply.update(claim=f['address'],records={})
                for key,(ok,proof) in checks.items():
                    require(ok,(key,proof));reply[key]='PASS';reply['records'][key]=record('gate',proof,key)
                value=reply['records'];self.proofs['gate']=self.files()
            elif op=='examiner.independent':
                value=examine(self.name,self.paths)
                require(value and self.files()==self.proofs['gate'],'independent evidence or identity missing')
                reply['independent_witness']=record('witness',value);self.proofs['exam']=value
            elif op=='horus.root_join':
                require(self.proofs.get('exam') and self.files()==self.proofs['gate'],'join changed')
                value=self.wire(self.paths)
            elif op=='horus.reduce':
                require(self.files()==self.proofs['gate'],'stale build')
                value=self.files();self.proofs['snapshot']=value
            elif op=='horus.deliver':
                require(f['false_battery']['verdict']=='PASS' and self.files()==self.proofs['snapshot'],'unqualified')
                dst=self.work/'delivered';shutil.copytree(self.work/'own',dst)
                require(inventory(dst)==self.proofs['snapshot']['own'],'recipient bytes differ')
                paths=[str(dst/c) for c in self.cards]
                value=dict(files=inventory(dst),wire=self.wire(paths),exam=examine(self.name,paths),battery=f['false_battery']['run'])
                reply['recipient_effect']=record('effect',value);self.delivered=value
            else:
                write(self.work/('unbound-'+ticket+'.json'),{k:v for k,v in f.items() if not callable(v)})
                self.run.need(False,'unbound operation '+op+' '+scope)
            key=self.save(ticket+'-'+phase,dict(op=op,phase=phase,actor=who,result=value))
            return dict(reply,output=f['output'],value=value,current=True,consumed=True,evidence=key)
        return act
    def judge(self):
        body=self.proofs['report'];rows=body['rows'];files=self.files()
        scopes=['card:'+c for c in self.cards]+['ROOT']
        marks={s:self.run.read(self.run.state['born'][s]['value']) for s in scopes}
        actual={(r['feature'],r['test']) for r in rows if r['test']!='wiring'}
        expected={(s.removeprefix('card:'),m['test']) for s in scopes for m in marks[s]['marks'] if m['verdict']=='ADMITTED'}
        clean=all(sha(Path(p).read_bytes())==d for b in marks.values() for p,d in b['files'].items())
        return {'G1':(all(m['marks'] for m in marks.values()) and all(self.modules[c] in inventory(Path(p)) for c,p in zip(self.cards,self.paths)),self.modules),
                'G2':(actual==expected and all(not m['open'] for m in marks.values()),dict(actual=sorted(actual),expected=sorted(expected))),
                'G3':(body['green'] and all(r['status']=='green' for r in rows) and not body.get('faults'),body['summary']),
                'G4':(self.wire(self.paths)==self.proofs['wire'],self.proofs['wire']),
                'G5':(clean and self.run.spec_file() and Path(self.run.spec_file()).read_bytes()==self.spec.read_bytes(),files),
                'G6':(not self.run.open_findings() and not self.run.state['deferred'] and not any(x['left'] for x in self.run.state.get('compiled',{}).values()),self.run.state.get('compiled',{}))}
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('name',choices=['parking','ride-card'])
    parser.add_argument('ticket',type=str)
    parser.add_argument('--guard',action='store_true',help='guard is enabled by default')
    parser.add_argument('--break-cap',action='store_true')
    parser.add_argument('--bad-repair',action='store_true')
    args=parser.parse_args()
    if not args.ticket.isalnum() or (args.break_cap and args.name!='parking') or (args.bad_repair and not args.break_cap):
        parser.error('use a fresh alphanumeric ticket and valid Parking challenge')
    host=Host(args.name,ROOT/'runs'/args.ticket,True)
    try:
        host.run.run(4)
        require(host.delivered and host.run.complete,'no delivery')
        write(host.work/'delivery.json',host.delivered)
        host.event('DELIVERED',files=host.delivered['files'])
    finally:
        write(host.work/'diagnosis.json',dict(notes=host.run.state.get('notes',[]),deferred=host.run.state.get('deferred',{}),switched=host.run.state.get('switched',{})))

