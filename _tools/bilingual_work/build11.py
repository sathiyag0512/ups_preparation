import re, sys, os, importlib.util
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'11-panchayats-municipalities.html'; EX=D+'01-historical-background-making-bilingual.html'
OUT=D+'11-panchayats-municipalities-bilingual.html'
W=os.path.dirname(os.path.abspath(__file__))+'/'
def cleaned():
    s=open(SRC,encoding='utf-8').read()
    return re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',s,flags=re.S)
MARK=['<h3>2. 73rd','<h3>3. Gram Sabha','<h3>5. 74th','<h3>6. Urban','<h3>8. Local','<h3>Practice MCQs','<h3>Themes and']
def chunks():
    s=cleaned(); i=s.index('<h1>'); head=s[:i]; body=s[i:]
    pos=[0]+[body.index(m) for m in MARK]+[len(body)]
    return head,[body[pos[k]:pos[k+1]] for k in range(len(pos)-1)]
UN=re.compile(r'<h[1-4]>.*?</h[1-4]>|<div class="(?:box|note)">.*?</div>|<tr>.*?</tr>|<li>.*?</li>|<p(?: class="nav")?>.*?</p>|<details>.*?</details>',re.S)
def units(c):
    out=[]
    for m in UN.finditer(c):
        t=m.group(0)
        if t.startswith('<p><a href="index.html">'): continue
        out.append(m)
    return out
def apply(c,T):
    ms=units(c)
    assert len(ms)==len(T),(len(ms),len(T))
    r=[];last=0
    for m,t in zip(ms,T):
        r.append(c[last:m.start()]);s=m.group(0);last=m.end()
        if s.startswith('<h'):
            s+='<span class="tl tl-h" lang="ta">%s</span>'%t
        elif s.startswith('<div'):
            s=s[:-6]+'<div class="tl" lang="ta">%s</div></div>'%t
        elif s.startswith('<tr>'):
            n=len(re.findall(r'<t[hd]>',s))
            s+='<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(n,t)
        elif s.startswith('<li>'):
            s=s[:-5]+'<div class="tl" lang="ta">%s</div></li>'%t
        elif s.startswith('<p'):
            s+='<div class="tl" lang="ta">%s</div>'%t
        elif s.startswith('<details>'):
            s=s[:-10]+'<div class="tl" lang="ta">%s</div></details>'%t
        r.append(s)
    r.append(c[last:]); return ''.join(r)
if __name__=='__main__':
    mode,n=sys.argv[1],int(sys.argv[2]); head,ch=chunks(); c=ch[n-1]
    if mode=='dump':
        for i,m in enumerate(units(c)): print(i,m.group(0)[:70].replace('\n',' '))
        sys.exit()
    spec=importlib.util.spec_from_file_location('t',W+'ta%d.py'%n); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    res=apply(c,mod.T)
    if n==1:
        ex=open(EX,encoding='utf-8').read(); st=re.search(r'<style>.*?</style>',ex,re.S).group(0)
        h='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Panchayats and Municipalities (தமிழ் + English)</title><link rel="stylesheet" href="../assets/style.css">'+st+'</head><body>\n'
        h+='<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="11-panchayats-municipalities.html">Original (English only)</a> | <a href="index.html">Index</a></div>\n'
        h+='<p><a href="index.html">&larr; Polity and Governance index</a></p>\n'
        res=h+res; open(OUT,'w',encoding='utf-8').write(res)
    else:
        open(OUT,'a',encoding='utf-8').write(res)
    print('ok',n,len(T:=mod.T))
