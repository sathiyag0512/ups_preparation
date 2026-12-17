import re,sys,os
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'12-constitutional-statutory-bodies.html'
OUT=D+'12-constitutional-statutory-bodies-bilingual.html'
HERE=os.path.dirname(os.path.abspath(__file__))
REF=D+'01-historical-background-making-bilingual.html'
def lines():
    return [l for l in open(SRC,encoding='utf-8').read().split('\n') if 'class="ta" lang="ta"' not in l]
def style():
    r=open(REF,encoding='utf-8').read()
    return re.search(r'<style>.*?</style>',r,re.S).group(0)
BAN='<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="12-constitutional-statutory-bodies.html">Original (English only)</a> | <a href="index.html">Index</a></div>'
def tl(t): return '<div class="tl" lang="ta">%s</div>'%t
def process(T):
    """returns list of (uid, text) per output line; uid=unit id for ordering; T dict id->tamil (may be missing -> None)"""
    out=[];uid=0;units=[]
    L=lines();i=0
    def get(u):
        return T.get(u)
    while i<len(L):
        l=L[i]
        if i==0:
            l=l.replace('</title>',' (தமிழ் + English)</title>').replace('</head>',style()+'</head>')
            l=l.replace('<body>','<body>\n'+BAN)
            out.append((uid,l));i+=1;continue
        m=re.match(r'<h([1-4])>',l)
        if m:
            uid+=1;units.append((uid,l))
            t=get(uid)
            out.append((uid,l+('<span class="tl tl-h" lang="ta">%s</span>'%t if t else '')));i+=1;continue
        if l.startswith('<div class="box"') or l.startswith('<div class="note"'):
            if l.endswith('</div>'):
                blk=[l];j=i
            else:
                j=i
                while not L[j].endswith('</div>'): j+=1
                blk=L[i:j+1]
            uid+=1;units.append((uid,' '.join(blk)))
            t=get(uid);last=blk[-1]
            if t: blk[-1]=last[:-6]+tl(t)+'</div>'
            out.append((uid,'\n'.join(blk)));i=j+1;continue
        if l.startswith('<tr>'):
            n=len(re.findall(r'<t[dh]',l))
            uid+=1;units.append((uid,l));t=get(uid)
            out.append((uid,l+('<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(n,t) if t else '')));i+=1;continue
        if l.startswith('<li>') and l.endswith('</li>'):
            uid+=1;units.append((uid,l));t=get(uid)
            out.append((uid,l[:-5]+(tl(t) if t else '')+'</li>'));i+=1;continue
        if l.startswith('<p'):
            if '<details><summary>Answer</summary>' in l:
                a,b=l.split('<details>',1)
                uid+=1;units.append((uid,a));t=get(uid)
                u1=uid
                uid+=1;units.append((uid,'<details>'+b));t2=get(uid)
                b='<details>'+b
                assert b.endswith('</details>')
                s=a+(tl(t) if t else '')+b[:-10]+(tl(t2) if t2 else '')+'</details>'
                out.append((uid,s));i+=1;continue
            assert l.endswith('</p>'),l[:60]
            uid+=1;units.append((uid,l));t=get(uid)
            out.append((uid,l+(tl(t) if t else '')));i+=1;continue
        out.append((uid,l));i+=1
    return out,units
def load():
    T={}
    for f in sorted(os.listdir(HERE)):
        if f.startswith('part') and f.endswith('.txt'):
            for ln in open(os.path.join(HERE,f),encoding='utf-8'):
                ln=ln.rstrip('\n')
                if not ln.strip():continue
                n,t=ln.split('|',1);T[int(n)]=t.strip()
    return T
if __name__=='__main__':
    cmd=sys.argv[1]
    T=load()
    out,units=process(T)
    if cmd=='dump':
        for u,t in units: print(u,re.sub(r'<[^>]+>','',t)[:70])
    elif cmd=='build':   # build lo hi : writes (w if lo==1 else appends) units lo..hi
        lo,hi=int(sys.argv[2]),int(sys.argv[3])
        miss=[u for u,_ in units if lo<=u<=hi and u not in T]
        assert not miss,('missing',miss)
        chunk=[t for u,t in out if (lo<=u<=hi) or (lo==1 and u==0)]
        # lines with uid==0 (head) belong to part with lo==1
        mode='w' if lo==1 else 'a'
        open(OUT,mode,encoding='utf-8').write('\n'.join(chunk)+'\n')
    elif cmd=='count':
        print(len(units),len(T),[u for u,_ in units if u not in T][:5])
