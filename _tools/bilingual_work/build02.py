import sys, re, importlib.util
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'02-preamble-features-schedules.html'
OUT=D+'02-preamble-features-schedules-bilingual.html'
HEAD=open(D+'01-historical-background-making-bilingual.html',encoding='utf-8').read().split('\n')
# head lines 1..4 of example: doctype+style (line1 ends at </style></head><body>), banner line 2
def tl(t): return '<div class="tl" lang="ta">%s</div>'%t
def hs(t): return '<span class="tl tl-h" lang="ta">%s</span>'%t
def build(part,start,end,mode):
    spec=importlib.util.spec_from_file_location('p',part); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    T=dict(m.T); used=set(); out=[]
    L=open(SRC,encoding='utf-8').read().split('\n')
    for n in range(start,end+1):
        s=L[n-1]
        if s.startswith('<div class="ta" lang="ta">'): continue
        if n==1:
            h=HEAD[0].replace('Historical Background, Constituent Assembly, Sources (தமிழ் + English)','Preamble, Features, Schedules, Citizenship, Territory (தமிழ் + English)')
            assert 'Preamble, Features' in h
            out.append(h)
            out.append(re.sub(r'<a href="01-historical-background-making.html">','<a href="02-preamble-features-schedules.html">',HEAD[1]))
            continue
        v=T.get(n)
        if v is not None: used.add(n)
        if re.match(r'<h[1-6]>',s):
            out.append(s+hs(v)); continue
        if s.startswith('<tr'):
            c=len(re.findall(r'<t[dh][ >]',s)); out.append(s); out.append('<tr class="ta-row"><td colspan=%d>%s</td></tr>'%(c,v)); continue
        if s.startswith('<li>') and s.endswith('</li>'):
            out.append(s[:-5]+tl(v)+'</li>'); continue
        if s.startswith('<details>') and s.endswith('</details></li>'):
            q,a=v; out.append(tl(q)); out.append(s[:-len('</details></li>')]+tl(a)+'</details></li>'); continue
        if s.startswith('<p>'):
            out.append(s); out.append(tl(v)); continue
        if v is not None and v.startswith('IN:'):
            assert s.endswith('</div>'); out.append(s[:-6]+tl(v[3:])+'</div>'); continue
        if s.endswith('</div>') and (s.startswith('<div') or n in (353,359)):
            out.append(s); out.append(tl(v)); continue
        out.append(s)
        if v is not None: raise SystemExit('unexpected key line %d'%n)
    extra=set(T)-used
    assert not extra, extra
    open(OUT,'w' if mode=='w' else 'a',encoding='utf-8').write('\n'.join(out)+'\n')
    print('ok',start,end,len(used))
build(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
