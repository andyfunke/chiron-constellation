"""Fetch exactly the recorded sources, honoring file-level dependencies."""
import concurrent.futures, hashlib, json, os, re, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
pkg=ROOT/'runs/package'
entry=ROOT/'skills/chiron-constellation'
sys.path.insert(0,str(entry/'scripts'))
import dispatch
def materialize():
    groups={}
    mods=json.loads((entry/'references/constellation-lock.json').read_bytes())['skills']
    for mod in mods.values():
        for f in mod['files'].values():
            groups.setdefault((f.get('repo',mod['repo']), f.get('commit',mod['commit'])),[]).append(f)
    def fetch(pair):
        repo,sha=pair
        if not re.fullmatch('andyfunke/[a-zA-Z-]+',repo) or not re.fullmatch('[a-f0-9]{40}',sha):
            raise ValueError(repo)
        d=ROOT/'runs/sources'/sha
        d.mkdir(parents=True,exist_ok=True)
        def git(*args):
            return subprocess.check_output(['git','-C',str(d),*args],timeout=45,env=dict(os.environ,GIT_TERMINAL_PROMPT='0'))
        git('init','-q')
        if not (d/'.git/FETCH_HEAD').exists() or not (d/'.git/FETCH_HEAD').read_text().startswith(sha):
            git('fetch','-q','--depth=1','https://github.com/'+repo+'.git',sha)
        for item in groups[pair]:
            data=git('show',sha+':'+item['repository_path'])
            if hashlib.sha256(data).hexdigest()!=item['sha256']:raise ValueError(item['path'])
            dst=(pkg/item['path']).resolve()
            if not dst.is_relative_to(pkg/'references/patrons'):raise ValueError(dst)
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(data)
        print(repo,sha[:10],len(groups[pair]),flush=True)
    with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(fetch,groups))
    print('Verified',len(dispatch.verify(pkg)),'modules')
if __name__=='__main__':materialize()
