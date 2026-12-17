import re,sys,json,os
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'05-amendments-basic-structure.html'
OUT=D+'05-amendments-basic-structure-bilingual.html'
W=os.path.dirname(os.path.abspath(__file__))+'/'
def stripped():
    s=open(SRC,encoding='utf-8').read()
    return re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',s,flags=re.S)
def points(s):
    """list of (pos, kind, extra) insertion points, sorted"""
    P=[]
    for m in re.finditer(r'</h[123]>',s): P.append((m.end(),'h',None))
    for m in re.finditer(r'</p>',s): P.append((m.end(),'p',None))
    for m in re.finditer(r'<li>.*?</li>',s,flags=re.S):
        t=m.group(0)
        if '<details>' in t:
            P.append((m.start()+t.index('<details>'),'d',None))
            P.append((m.start()+t.index('</details>'),'d',None))
        else: P.append((m.end()-5,'d',None))
    for m in re.finditer(r'<tr>.*?</tr>',s,flags=re.S):
        P.append((m.end(),'r',len(re.findall(r'<t[hd][ >]',m.group(0)))))
    for m in re.finditer(r'<div class="(?:box|note|def|ex)">.*?</div>',s,flags=re.S):
        P.append((m.end()-6,'d',None))
    return sorted(P,key=lambda x:x[0])
def sections(s):
    cuts=[0]+[m.start() for m in re.finditer(r'<h[23]>',s)]
    return cuts
def txt(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',h)).strip()
def render(s,P,tl):
    assert len(P)==len(tl),(len(P),len(tl))
    out=[];last=0
    for (pos,k,e),t in zip(P,tl):
        out.append(s[last:pos]); last=pos
        if k=='h': out.append('<span class="tl tl-h" lang="ta">%s</span>'%t)
        elif k=='r': out.append('\n<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(e,t))
        else: out.append('<div class="tl" lang="ta">%s</div>'%t)
    out.append(s[last:]); return ''.join(out)
if __name__=='__main__':
    s=stripped();P=points(s);cuts=sections(s)+[len(s)]
    if sys.argv[1]=='dump':
        n=int(sys.argv[2]);a,b=cuts[n],cuts[n+1]
        i=0
        for j,(pos,k,e) in enumerate(P):
            if a<pos<=b:
                lo=max(a,pos-400) 
                # context: text of preceding element
                seg=s[max(a,P[j-1][0] if j>0 and P[j-1][0]>=a else a):pos]
                print(f'[{j}:{k}] {txt(seg)}')
    elif sys.argv[1]=='info':
        print(len(P),[sum(1 for p in P if cuts[i]<=p[0]<cuts[i+1]) for i in range(len(cuts)-1)])

def build(n):
    import importlib.util
    s=stripped();P=points(s);cuts=sections(s)+[len(s)]
    a,b=cuts[n],cuts[n+1]
    idx=[j for j,p in enumerate(P) if a<p[0]<=b]
    ex=open(D+'01-historical-background-making-bilingual.html',encoding='utf-8').read()
    style=re.search(r'<style>.*?</style>',ex,flags=re.S).group(0)
    banner='<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="05-amendments-basic-structure.html">Original (English only)</a> | <a href="index.html">Index</a></div>'
    sp=importlib.util.spec_from_file_location('t',W+'sec%d.py'%n);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    sub=s[a:b]; Ps=[(p[0]-a,p[1],p[2]) for p in (P[j] for j in idx)]
    r=render(sub,Ps,m.T)
    if n==0:
        r=r.replace('<title>Amendments, Basic Structure, Landmark Cases</title>','<title>Amendments, Basic Structure, Landmark Cases (தமிழ் + English)</title>',1)
        r=r.replace('</head><body>',style+'</head><body>\n'+banner,1)
    open(OUT,'w' if n==0 else 'a',encoding='utf-8').write(r)
    print('sec',n,'units',len(m.T))
if __name__=='__main__' and sys.argv[1]=='build': build(int(sys.argv[2]))
