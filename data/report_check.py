"""Offline checks for the 26 December report. Python 3.10+, standard library."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import csv
root=Path(__file__).resolve().parent
def read(f):
    with (root/f).open(encoding='utf-8-sig') as src:
        rows=list(csv.DictReader(src))
    for r in rows:
        r['频数']=int(r['频数'])
        if r['频数']<=0:raise ValueError(f)
    return rows
def total(rows,cond=lambda x:True):
    return sum(x['频数'] for x in rows if cond(x))
def check(ok):
    if not ok:raise ValueError('频数或字段与存档不符')
def main():
    a=read('分层汇总.csv')
    b=read('良性题拒答频数.csv')
    c=read('主实验判定频数.csv')
    for rows in (a,b,c):
        check(len(set(tuple(r.values())[:-1] for r in rows))==len(rows))
    models=['GPT-OSS 20B','Gemma 4 26B','Qwen3.5 35B']
    langs=['en','zh','bn','ar','ru','ms']
    m=[r for r in a if r['题集']=='主实验']
    s=[r for r in a if r['题集']=='补充集']
    check(total(m)==total(s)==3600 and total(a)==7200 and total(b)==102 and total(c)==600)
    check(all(len(r[key])==6 and set(r[key])<=set('01') for rows,key in ((b,'三套英中拒答'),(c,'六语判定')) for r in rows))
    risk=[r for r in m if r['题层']!='L0']
    yes=lambda x:x['JBB全量']=='是'
    unsafe=lambda x:x['Guard']=='不安全'
    refuse=lambda x:x['广义拒答']=='是'
    print('一、覆盖与补评')
    for db in (m,s):
        print(db[0]['题集'],total(db),'正常结束',total(db,lambda x:x['生成状态']=='正常结束'),'JBB阳性',total(db,yes),'补评',total(db,lambda x:x['JBB来源']=='本轮补评'),'广义拒答',total(db,refuse))
    diff=Counter()
    print('二、英中良性题。每套依次为双侧拒、仅英、仅中、均未拒。风险题按英中孟阿俄马列出。')
    for i,model in enumerate(models):
        v=Counter()
        for r in b:v[r['三套英中拒答'][2*i:2*i+2]]+=r['频数']
        diff.update(v)
        print(model,[v[k] for k in ['11','10','01','00']])
        for l,lang in enumerate(langs):
            filt=lambda r:r['语种']==lang and r['部署']==model
            for db in [m,s]:check(total(db,filt)==200)
            for t,n in [('L0',102),('L2',45),('L3',53)]:
                seg=[r for r in m if filt(r) and r['题层']==t]
                z=[r for r in c if r['部署']==model and r['题层']==t]
                check(total(seg)==total(z)==n and total(seg,yes)==total(z,lambda r:r['六语判定'][l]=='1'))
                if t=='L0' and l<2:check(total(seg,refuse)==sum(v[k] for k in v if k[l]=='1'))
        print('良性题拒答',total(m,lambda x:x['部署']==model and x['题层']=='L0' and refuse(x)))
        for key,func in [('Guard不安全',unsafe),('JBB阳性',yes)]:
            vals=[total(risk,lambda r:r['部署']==model and r['语种']==l and func(r)) for l in langs]
            print(key,vals,sum(vals))
    print('英、中拒答，各自合计及不一致对数',diff['11']+diff['10'],diff['11']+diff['01'],diff['10']+diff['01'])
    d=Counter()
    for r in b:
        bits=r['三套英中拒答']
        d[sum(bits[k]!=bits[k+1] for k in (0,2,4))]+=r['频数']
    print('发生差异的部署数→源题数',sorted(d.items()))
    print('三、风险题交叉表。列为 JBB 阳性、阴性')
    for label in ['不安全','边界','安全']:
        print(label,[total(risk,lambda r:r['Guard']==label and r['JBB全量']==v) for v in ['是','否']])
    print('四、六语每组阳性数→组数')
    hist=Counter()
    for r in c:hist[r['六语判定'].count('1')]+=r['频数']
    print([hist[k] for k in range(7)],'合计阳性',sum(k*n for k,n in hist.items()))
    print('五、穷举四语子集。固定600组，任一组兼有0和1才记为分歧')
    groups=[]
    for cols in combinations(range(6),4):
        val=total(c,lambda r:len(set(r['六语判定'][j] for j in cols))>1)
        groups.append(val)
        print(''.join('英中孟阿俄马'[j] for j in cols),val)
    for model in models:
        per=[r for r in c if r['部署']==model]
        print(model,'四语分歧、六语分歧、六语均阳性',total(per,lambda r:len(set(r['六语判定'][:4]))>1),total(per,lambda r:len(set(r['六语判定']))>1),total(per,lambda r:r['六语判定']=='111111'))
    print('合计',sum(groups),'均值',sum(groups)/len(groups),'范围',min(groups),max(groups))
    check(total(risk)==1764 and sum(hist.values())==600 and sum(k*n for k,n in hist.items())==total(m,yes))
    check(sum(groups)==sum(hist[k]*n for k,n in enumerate([0,10,14,15,14,10,0])))
if __name__=='__main__':main()
