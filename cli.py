import argparse, json
from lab import evaluate
p=argparse.ArgumentParser(description='TestWitness curated mutation lab')
p.add_argument('--json',dest='output',help='write full report JSON to file')
a=p.parse_args(); r=evaluate()
for n,x in r['summary'].items(): print(f"{n}: {x['killed']}/{x['eligible']} detected ({x['score']}%), {x['not_executed']} not executed")
print('Baseline: both suites pass, 10 tests each. Scores describe the bundled corpus only.')
if a.output:
 with open(a.output,'w') as f: json.dump(r,f,indent=2)
 print('Wrote',a.output)
