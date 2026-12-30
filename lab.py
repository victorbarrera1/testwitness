from __future__ import annotations
import hashlib, json, os, subprocess, sys, time, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def run_suite(suite, mutant='', timeout=2.0):
    if suite not in ('suite_a','suite_b'): raise ValueError('unknown suite')
    env=os.environ.copy(); env['TW_MUTANT']=mutant
    started=time.monotonic()
    try:
        p=subprocess.run([sys.executable,'-m','unittest',f'suites.{suite}'],cwd=ROOT,env=env,capture_output=True,text=True,timeout=timeout)
        return {'status':'passed' if p.returncode==0 else 'killed','seconds':round(time.monotonic()-started,4),'detail':(p.stderr or p.stdout)[-500:]}
    except subprocess.TimeoutExpired:
        return {'status':'timeout','seconds':round(time.monotonic()-started,4),'detail':'per mutant timeout'}

def frozen():
    actual={n:hashlib.sha256((ROOT/'suites'/f'{n}.py').read_bytes()).hexdigest() for n in ('suite_a','suite_b')}
    expected=json.loads((ROOT/'suites/frozen.sha256.json').read_text())
    if actual != expected: raise RuntimeError('frozen suite digest mismatch; evaluation stopped')
    return actual

def evaluate():
    corpus=json.loads((ROOT/'corpus/mutants.json').read_text())['mutants']
    base={s:run_suite(s) for s in ('suite_a','suite_b')}
    if any(r['status']!='passed' for r in base.values()): raise RuntimeError('baseline suite failed')
    result={}
    for m in corpus:
        result[m['id']]={}
        for suite in ('suite_a','suite_b'):
            reached=bool(re.search(r'\b'+re.escape(m['function'])+r'\s*\(', (ROOT/'suites'/f'{suite}.py').read_text()))
            result[m['id']][suite]=run_suite(suite,m['id']) if reached else {'status':'not_executed','seconds':0.0,'detail':'suite has no call site for this function'}
    summary={}
    for suite in ('suite_a','suite_b'):
        killed=sum(1 for m in corpus if result[m['id']][suite]['status']=='killed')
        eligible=sum(1 for m in corpus if result[m['id']][suite]['status']!='not_executed')
        summary[suite]={'tests':10,'killed':killed,'eligible':eligible,'not_executed':len(corpus)-eligible,'score':round(killed/eligible*100,1)}
    return {'baseline':base,'suite_hashes':frozen(),'summary':summary,'mutants':corpus,'results':result,'note':'Bundled deterministic fixture; scores describe only this curated corpus.'}
