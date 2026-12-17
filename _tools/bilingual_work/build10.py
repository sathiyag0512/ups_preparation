import re,sys,os,glob
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
W=os.path.dirname(os.path.abspath(__file__))+'/t10/'
SRC=D+'10-centre-state-relations.html'; OUT=D+'10-centre-state-relations-bilingual.html'
lines=[l for l in open(SRC,encoding='utf-8').read().split('\n') if not l.startswith('<div class="ta" lang="ta">')]
# items: ('raw',text) or ('unit',kind,payload)
items=[];i=0
def sections():
    secs=[[]]
    for it in items:
        if it[0]=='unit' and it[1]=='h' : secs.append([])
        secs[-1].append(it)
    return secs
while i<len(lines):
    l=lines[i]
    if l.startswith('<div class="box">'):
        blk=[l]
        while not blk[-1].rstrip().endswith('</div>'):
            i+=1; blk.append(lines[i])
        items.append(('unit','box','\n'.join(blk)))
    elif re.match(r'<h[1-4]>',l): items.append(('unit','h',l))
    elif l.startswith('<li>'): items.append(('unit','li',l))
    elif l.startswith('<tr>'): items.append(('unit','tr',l))
    elif l.startswith('<div class="note">'): items.append(('unit','note',l))
    elif l.startswith('<p class="nav">'): items.append(('unit','nav',l))
    elif l.startswith('<p>'):
        m=re.match(r'^(<p>.*?</p>)(<details>.*</details>)?$',l)
        if m.group(2): items.append(('unit','pd',l))
        else: items.append(('unit','p',l))
    else: items.append(('raw',l))
    i+=1
secs=sections()
def tag(t): return '<div class="tl" lang="ta">%s</div>'%t
def render(it,t):
    k,s=it[1],it[2]
    if k=='h': return s+'<span class="tl tl-h" lang="ta">%s</span>'%t
    if k=='li': return s[:-5]+tag(t)+'</li>'
    if k=='box': return s[:-6]+tag(t)+'</div>'
    if k=='tr':
        n=len(re.findall(r'<t[dh][ >]',s)) if False else len(re.findall(r'<t[dh]>',s))
        return s+'<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(n,t)
    if k=='note': return s+'\n'+tag(t)
    if k in('p','nav'): return s+tag(t)
    if k=='pd':
        a,b=t if isinstance(t,tuple) else (None,None)
        m=re.match(r'^(<p>.*?</p>)(<details>.*)</details>$',s)
        return m.group(1)+tag(a)+m.group(2)+tag(b)+'</details>'
def nunits(sec): return sum((2 if it[1]=='pd' else 1) for it in sec if it[0]=='unit')
import re as _re
_h=open(D+'01-historical-background-making-bilingual.html',encoding='utf-8').read().split('</style></head>')[0]
HEAD=_re.sub(r'<title>.*?</title>','<title>Centre-State Relations (தமிழ் + English)</title>',_h,1)+'</style></head>'
assert '<link rel="stylesheet" href="../assets/style.css">' in HEAD
BAN='<body>\n<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="10-centre-state-relations.html">Original (English only)</a> | <a href="index.html">Index</a></div>'
if __name__=='__main__':
    if len(sys.argv)>1:
        for n,s in enumerate(secs):
            print(n,nunits(s),[ (it[1],re.sub(r'<[^>]+>','',it[2])[:30]) for it in s if it[0]=='unit'] if sys.argv[1]=='dump' else '')
        sys.exit()
    out=[];total=0
    for n,s in enumerate(secs):
        f=W+'p%02d.py'%n
        if not os.path.exists(f): print('missing section',n); break
        ns={};exec(open(f,encoding='utf-8').read(),ns);T=ns['T']
        assert len(T)==nunits(s),(n,len(T),nunits(s))
        ti=0
        for it in s:
            if it[0]=='raw': out.append(it[1] if not it[1].startswith('<!doctype') else '');continue
            if it[1]=='pd': t=(T[ti],T[ti+1]);ti+=2
            else: t=T[ti];ti+=1
            out.append(render(it,t))
        total+=len(T)
        # incremental save
        body='\n'.join(out)
        pre=HEAD+'</head>'
        open(OUT,'w',encoding='utf-8').write(HEAD+BAN+body+'\n')
    print('units',total)
