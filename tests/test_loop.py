"""CC-01.1 acceptance. Run against an extracted skill directory."""
import sys, json, unittest, itertools
from pathlib import Path
from collections import Counter
root=Path(sys.argv.pop(1))
sys.path.insert(0,str(root/'scripts'))
rail=json.loads((root/'references/pantheon-rail.json').read_bytes())
nodes=['megistus.'+n for n in 'testgen test_gate plan code root_integration_testgen wire_gate'.split()]
fields='run epoch node caller occurrence attempt authority_revision evidence_revision'.split()
def frame(node):
    return dict.fromkeys(fields,'A') | dict(node=node,history=['inplace'],promise='sort copy',ancestors=[])
def cases(f):
    fails=0
    for n in range(5):
        for a in itertools.product([-1,0,1],repeat=n):
            b=list(a)
            c=f(b)
            fails+=not (tuple(b)==a and isinstance(c,list) and Counter(c)==Counter(a) and all(x<=y for x,y in zip(c,c[1:])))
    return fails
def inplace(a):
    a.sort()
    return a
class Test(unittest.TestCase):
    def setUp(self):
        from convergence import advance
        self.advance=advance
    def trial(self,node,edit=None,decision='fresh',state=None,graph=None):
        f=frame(node)
        state={} if state is None else state
        calls=[]
        def act(role,arg):
            calls.append(role)
            if role=='ada.checkpoint':
                self.assertEqual(arg['history'],['inplace'])
                out=dict(f,move=decision,program='P',message=None)
            elif role=='horus.intervene':
                self.assertEqual(arg['move'],decision)
                out=dict(f,program='P',effect='returned',result={'fresh':sorted,'other':lambda a:sorted(set(a))}[arg['move']])
            else:
                self.assertEqual(role,node)
                return cases(arg['result'])
            if edit: edit(role,out)
            return out
        return self.advance(graph or rail,f,state,act),calls
    def test_assay(self):
        self.assertEqual([cases(f) for f in (lambda a:a.sort(),inplace,sorted,lambda a:sorted(set(a)))],[121,86,0,105])
    def test_delivery(self):
        for n in nodes:
            for move,bad in [('fresh',0),('other',105)]:
                self.assertEqual(self.trial(n,decision=move),(bad,['ada.checkpoint','horus.intervene',n]))
            for key in fields:
                for source in ['ada.checkpoint','horus.intervene']:
                    result,log=self.trial(n,lambda r,d:d.update({key:'B'}) if r==source else None)
                    self.assertNotIn(n,log)
            self.assertEqual(self.trial(n,lambda r,d:d.update(note='irrelevant'))[0],0)
            for k,v in [('effect','unknown'),('program','other'),('result',None)]:
                _,log=self.trial(n,lambda r,d:d.update({k:v}) if r=='horus.intervene' else None)
                self.assertNotIn(n,log)
            for move in ['hold','reconcile','authority','preserve','exhausted']:
                self.assertEqual(self.trial(n,decision=move)[1],['ada.checkpoint'])
    def test_removal(self):
        import copy
        for n in nodes:
            for src in (n,'ada.checkpoint'):
                g=copy.deepcopy(rail)
                g['edges']=[e for e in g['edges'] if e['from']!=src]
                self.assertNotIn(n,self.trial(n,graph=g)[1])
    def test_interleaving(self):
        for pair in itertools.permutations(nodes,2):
            s={}
            for n in pair:self.assertEqual(self.trial(n,state=s)[0],0)
            for n in pair:self.assertEqual(self.trial(n,state=s)[1],[])
    def test_preserve(self):
        for status in ['progress','active','qualified']:
            self.assertEqual(self.advance(rail,frame(nodes[0]),{},self.fail,status),status)
        f=frame(nodes[0])
        f['ancestors']=['Q']
        f['obstruction']='Q'
        self.assertEqual(self.advance(rail,f,{},self.fail),'return_to_parent')
if __name__=='__main__':unittest.main()
