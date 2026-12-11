# Chay tu thu muc goc cua kho; du lieu nam trong project/, vendor/, gen/
import os,sys,re,random,collections,csv,numpy as np
sys.path.insert(0,'app')
import classifier as c
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import classification_report,f1_score
random.seed(7)
GEN=re.compile(r"(_pb2(_grpc)?\.py|\.pb\.go|\.min\.(js|css)|package-lock\.json|yarn\.lock|poetry\.lock|\.designer\.cs)$",re.I)
def files(root):
    for d,ds,fs in os.walk(root):
        ds[:]=[x for x in ds if x not in('.git','__pycache__','.bin')]
        for f in fs:
            p=os.path.join(d,f)
            ok=os.path.splitext(f)[1].lower() in c.TEXT_EXT or GEN.search(f)
            if ok and not os.path.islink(p) and 50<os.path.getsize(p)<=1_500_000: yield p
pools=[collections.defaultdict(list) for _ in range(3)]
for root,kind in (('project',0),('vendor',1),('gen',1)):
    for p in files(root):
        parts=p.split(os.sep)
        if root=='project': g=parts[1]
        elif root=='gen': g=parts[1]
        else:
            g=parts[2] if parts[1]=='npm' else parts[2].split('.')[0]
        rel='/'.join(parts[2:])
        if GEN.search(p): pools[2][g].append(p)
        elif root!='gen' and not c.GEN_PATH_RE.search(rel) and not (root=='project' and c.VENDOR_RE.search(rel)): pools[kind][g].append(p)
rows=[]
for y,n in enumerate((700,700,600)):
    gs={g:random.sample(sorted(v),len(v)) for g,v in sorted(pools[y].items())}
    got=[]
    while len(got)<n and any(gs.values()):
        for g,v in gs.items():
            if v and len(got)<n: got.append((v.pop(),y,g))
    print(c.LABELS[y],len(got),'tep tu',len({r[2] for r in got}),'nguon'); rows+=got
X=[];y=[];G=[];demo=[]
for p,lab,g in rows:
    t=open(p,encoding='utf-8',errors='ignore').read()
    neutral='src/file'+os.path.splitext(p)[1]
    X.append(c.features(neutral,t)); y.append(lab); G.append(g)
    demo.append(c.classify(neutral,t)['label'])
X=np.array(X,float);y=np.array(y)
print('\n== Mo hinh demo (huan luyen mo phong) do tren tep that ==')
names=c.LABELS
print(classification_report([names[i] for i in y],demo,labels=names,digits=3,zero_division=0))
print('so tep bi REVIEW',demo.count('REVIEW'))
pred=np.zeros(len(y),int); fs=[]
for tr,te in StratifiedGroupKFold(5,shuffle=True,random_state=7).split(X,y,G):
    m=RandomForestClassifier(n_estimators=120,random_state=7).fit(X[tr],y[tr]); pred[te]=m.predict(X[te]); fs.append(f1_score(y[te],pred[te],average='macro'))
print('== Huan luyen tren tep that, kiem dinh cheo 5 phan theo nguon ==')
print(classification_report(y,pred,target_names=names,digits=3))
print('macro F1 tung phan',[round(v,3) for v in fs])
with open('dataset.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['path','label','source']); w.writerows((p,names[l],g) for p,l,g in rows)

# --- Luat, Decision Tree, mo hinh ket hop ---
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix
names=c.LABELS
def rule(f): return 2 if (f[5] or f[8]) else 1 if f[7] else None
def show(n,p):
    r=f1_score(y,p,labels=[0,1,2],average=None,zero_division=0); print(n,[round(v,3) for v in r],'macro',round(r.mean(),3))
show('rules',np.array([rule(f) if rule(f) is not None else 0 for f in X]))
dt=np.zeros(len(y),int); rf=dt.copy(); hy=dt.copy(); imp=0
for tr,te in StratifiedGroupKFold(5,shuffle=True,random_state=7).split(X,y,G):
    dt[te]=DecisionTreeClassifier(random_state=7).fit(X[tr],y[tr]).predict(X[te])
    m=RandomForestClassifier(n_estimators=120,random_state=7).fit(X[tr],y[tr]); imp=imp+m.feature_importances_/5
    pr=m.predict_proba(X[te]); rf[te]=pr.argmax(1)
    for i,p in zip(te,pr):
        k=int(p.argmax()); cf=p.max(); ru=rule(X[i])
        hy[i]=ru if ru is not None and (ru==k or cf<.6) else -1 if ru is not None else k if cf>=.6 else -1
show('tree',dt); show('rf',rf); show('hybrid',hy)
cov=(hy>=0).mean(); print('coverage',cov,'review',(hy<0).sum())
a=hy>=0; r=f1_score(y[a],hy[a],labels=[0,1,2],average=None); print('auto only',r.round(3),r.mean())
print(confusion_matrix(y,rf)); print(np.round(imp,3))
import collections as C
for k in range(3):
    ex=[os.path.splitext(rows[i][0])[1] for i in range(len(y)) if y[i]==k]; print(names[k],C.Counter(ex).most_common(8))
