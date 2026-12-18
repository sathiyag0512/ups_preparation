import re,html.parser,hashlib
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'03-fundamental-rights.html',encoding='utf-8').read().split('\n')
n=open(D+'03-fundamental-rights-bilingual.html',encoding='utf-8').read()
o=[l for l in o if not l.startswith('<div class="ta" lang="ta">')][1:]
s=re.sub(r'<div class="tl" lang="ta">.*?</div>','',n,flags=re.S)
s=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',s)
s=re.sub(r'<tr class="ta-row">.*?</tr>','',s)
s=s.split('\n'); i=[k for k,l in enumerate(s) if l.startswith('<p><a href="index.html">&larr;')][0]
s=s[i:]
while s and s[-1]=='': s.pop()
oo=o[1:] if False else o
oo=[l for l in oo]
j=[k for k,l in enumerate(oo) if l.startswith('<p><a href="index.html">&larr;')][0]; oo=oo[j:]
while oo and oo[-1]=='': oo.pop()
print('english identical:',s==oo, len(s),len(oo))
if s!=oo:
    for a,b in zip(s,oo):
        if a!=b: print(a[:200]);print(b[:200]);break
class P(html.parser.HTMLParser):
    V={'meta','link','br','hr','img','input'}
    def __init__(s): super().__init__(); s.st=[]; s.err=0
    def handle_starttag(s,t,a):
        if t not in s.V: s.st.append(t)
    def handle_endtag(s,t):
        if t in s.V: return
        if not s.st or s.st[-1]!=t: s.err+=1; print('mismatch',t,s.st[-3:],s.getpos())
        else: s.st.pop()
p=P(); p.feed(n); print('tags balanced:',p.err==0 and not p.st, p.st)
body=n
print('tl divs',len(re.findall(r'<div class="tl" lang="ta">',n)),'tl-h',len(re.findall(r'tl tl-h',n)),'ta-rows',len(re.findall(r'class="ta-row"',n)))
print('trs',len(re.findall(r'<tr><t',n)),'lis',len(re.findall(r'<li>',n)),'partial' , 'PARTIAL' in n)
