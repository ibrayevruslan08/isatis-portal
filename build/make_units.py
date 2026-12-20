# Builds units.json from src/*.tsv: the units transcribed from the ISATIS price lists on the developer's Drive (PDF, 01–07.12.2026).
# Columns: block no type floor bathrooms living balcony roof garden gross price [extra: view / plan type / plot]
import json,os,csv
here=os.path.dirname(os.path.abspath(__file__)); src=os.path.join(here,'..','src')
P={ # project id: (file, price-list date, {type code: (type id, rooms)}, extra column)
 'el2':('el2','2026-12-07',{'S':('s','Студия'),'1D':('1d','1+1'),'2D':('2d','2+1')},None),
 'hs':('hs','2026-12-01',{'S':('s','Студия'),'1':('1','1+1')},'view'),
 'inf':('inf','2026-12-03',{'1':('1','1+1'),'2':('2','2+1')},'pt'),
 'orc':('orc','2026-12-01',{'S':('s','Студия')},None),
 'ely':('ely','2026-12-01',{'S':('s','Студия'),'V':('v','3+1')},'plot'),
}
VIEW={'Sea / pool':'Вид на море и бассейн','Sea / garden':'Вид на море и сад'}
def floor(f):
    if f=='Ground': return 'Первый этаж'
    if f=='First': return 'Второй этаж'
    if f=='-': return 'Отдельная вилла'
    return str(int(f)+1)+'-й этаж'
num=lambda s: float(s) if '.' in s else int(s)
out={}
for pid,(fn,upd,tm,xc) in P.items():
    us=[]
    for r in csv.reader(open(os.path.join(src,fn+'.tsv')),delimiter='\t'):
        if not r or r[0].startswith('#'): continue
        blk,no,ty,fl,bath,net,bal,roof,gar,gross,price=r[:11]; x=r[11] if len(r)>11 else ''
        t,rooms=tm[ty]
        uid=(blk.replace(' ','')+'-'+no)
        u={'id':uid,'label':blk+'-'+no,'blk':blk,'t':t,'rooms':rooms,'floor':floor(fl),'gross':num(gross),'net':num(net)}
        if num(bal): u['bal']=num(bal)
        if num(roof): u['roof']=num(roof)
        if num(gar): u['garden']=num(gar)
        if num(bath): u['bath']=num(bath)
        if xc=='view' and x: u['view']=VIEW[x]
        if xc=='pt' and x: u['ptype']=x
        if xc=='plot' and x: u['plot']=num(x)
        u['price']=num(price); u['st']='a'; u['upd']=upd
        us.append(u)
    out[pid]=us
json.dump(out,open(os.path.join(here,'units.json'),'w'),ensure_ascii=False,indent=0)
print({k:len(v) for k,v in out.items()}, sum(len(v) for v in out.values()))
