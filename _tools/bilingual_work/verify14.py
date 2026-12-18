import re,sys
from html.parser import HTMLParser
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'14-governance-egovernance-civil-services.html',encoding='utf-8').read()
n=open(D+'14-governance-egovernance-civil-services-bilingual.html',encoding='utf-8').read()
V={'br','meta','link'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in V: s.st.append(t)
    def handle_endtag(s,t):
        if t in V: return
        if not s.st or s.st[-1]!=t: s.err.append((t,s.getpos()))
        else: s.st.pop()
p=P(); p.feed(n); print('unbalanced:',p.err[:5],p.st)
# english identical: remove tamil units from new, ta divs from old
strip=lambda s:re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',s,flags=re.S)
nn=re.sub(r'<div class="tl" lang="ta">.*?</div>','',n,flags=re.S)
nn=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',nn,flags=re.S)
nn=re.sub(r'<tr class="ta-row">.*?</tr>','',nn,flags=re.S)
oo=strip(o)
def body(s): return s.split('<body>',1)[1]
a=body(nn).replace('<div class="bi-banner">','',1); 
a=re.sub(r'^.*?</div>\n','',body(nn),count=1,flags=re.S)
b=body(oo)
print('english identical:',a==b, len(a),len(b))
if a!=b:
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y: print(repr(a[i-60:i+60]),repr(b[i-60:i+60]));break
cnt=lambda pat,s:len(re.findall(pat,s))
print('tl divs',cnt(r'<div class="tl" lang="ta">',n),'spans',cnt(r'tl tl-h',n),'rows',cnt(r'class="ta-row"',n))
print('p',cnt(r'<p[ >]',oo),'li',cnt('<li>',oo),'tr',cnt('<tr>',oo),'h',cnt(r'<h[1-4]>',oo),'details',cnt('<details>',oo),'box/note',cnt(r'<div class="(box|note)">',oo))
