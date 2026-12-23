"""usage: score.py copie.tsv corpus_dir  -- copie: id <TAB> tokens (d + ' par boucle, ? = illisible)"""
import sys,re,random,collections,os,unicodedata
H=os.path.dirname(os.path.abspath(__file__))
KEY={}
for l in open(H+'/key_ljs441.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=2 and re.match(r"^\d",p[0]): KEY[p[0].replace('"',"''")]=p[1]
assert len(KEY)==28,len(KEY)
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFKC',s) if not unicodedata.combining(c))
    return s.translate(str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي','ء':None,'ـ':None}))
def lexique(d):
    c=collections.Counter()
    for f in sorted(os.listdir(d)):
        if f.startswith('.'):continue
        c.update(re.findall('[ا-ي]+',norm(open(d+'/'+f,encoding='utf8').read())))
    return {w for w,n in c.items() if n>=3 and len(w)>=3}
def lire(f):
    r=[]
    for l in open(f,encoding='utf8'):
        if l.startswith('#') or not l.strip():continue
        p=l.rstrip('\n').split('\t'); r.append((p[0],re.findall(r"\d'*|\?",p[1])))
    return r
def couv(s,L):
    b=[0]*(len(s)+1)
    for i in range(1,len(s)+1):
        b[i]=b[i-1]
        for k in range(3,min(12,i)+1):
            if s[i-k:i] in L and b[i-k]+k>b[i]: b[i]=b[i-k]+k
    return b[-1]
def dec(t,K): return ''.join(K.get(x,'?') for x in t)
if __name__=='__main__':
    R=lire(sys.argv[1]); L=lexique(sys.argv[2]); n=sum(len(t) for _,t in R)
    S=lambda K:sum(couv(dec(t,K),L) for _,t in R)
    for i,t in R: print(i,' '.join(t),dec(t,KEY),sep='\t')
    v=S(KEY); rnd=random.Random(2596); ks=list(KEY); a=[];b=[]
    for _ in range(200):
        p=list(KEY.values()); rnd.shuffle(p); a.append(S(dict(zip(ks,p))))
    inv=KEY
    while len(b)<200:
        d=list('123456789'); rnd.shuffle(d); m=[0,1,2]; rnd.shuffle(m)
        if d==list('123456789') and m==[0,1,2]: continue
        K={}
        for k,x in KEY.items():
            g,q=k[0],len(k)-1
            K[k]=KEY[d[int(g)-1]+"'"*m[q]] if q<3 else x
        b.append(S(K))
    print(f'signes {n} lexique {len(L)} cle {v} ({v/n:.3f})')
    for nom,x in(('melange libre',a),('melange structure',b)): print(nom,'moy %.1f max %d ; >= cle : %d/200'%(sum(x)/200,max(x),sum(y>=v for y in x)))
