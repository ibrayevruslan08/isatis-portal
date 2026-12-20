# Appends the Isatis translations (build/dict_isatis.py) to i18n/dict.js, replacing older rows with the same Russian key.
import json,os,re,sys
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
from dict_isatis import T
p=os.path.join(here,'..','i18n','dict.js'); s=open(p).read()
head,body=s.split('window.ISD = [',1); body=body.rsplit('];',1)[0]
rows=json.loads('['+body.strip().rstrip(',')+']')
keys={r[0] for r in T}
rows=[r for r in rows if r[0] not in keys]
rows+=T
open(p,'w').write(head+'window.ISD = [\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n];\n')
print(len(rows),'rows')
