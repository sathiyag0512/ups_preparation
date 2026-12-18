import re
from html.parser import HTMLParser
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'10-centre-state-relations.html',encoding='utf-8').read().split('\n')
o='\n'.join(l for l in o if not l.startswith('<div class="ta" lang="ta">'))
b=open(D+'10-centre-state-relations-bilingual.html',encoding='utf-8').read()
# strip tamil
s=re.sub(r'<tr class="ta-row">.*?</tr>','',b)
s=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',s)
s=re.sub(r'\n?<div class="tl" lang="ta">.*?</div>','',s,flags=re.S)
body=lambda t:t.split('<body>',1)[1]
bb=body(s); bb=re.sub(r'^\n<div class="bi-banner">.*?</div>','',bb,count=1)
ob=body(o)
print('english identical:',bb.strip()==ob.strip())
if bb.strip()!=ob.strip():
    import difflib
    for d in list(difflib.unified_diff(ob.strip().split('\n'),bb.strip().split('\n'),lineterm='',n=0))[:10]:print(d[:200])
class P(HTMLParser):
    V={'meta','link','br','img','hr','input'}
    def __init__(s):super().__init__();s.st=[];s.err=0
    def handle_starttag(s,t,a):
        if t not in s.V:s.st.append(t)
    def handle_endtag(s,t):
        if t in s.V:return
        if s.st and s.st[-1]==t:s.st.pop()
        else:s.err+=1;print('mismatch',t,s.st[-3:])
p=P();p.feed(b);print('tags balanced:',p.err==0 and not p.st,p.st)
# counts
for tag,pat in [('p','<p>|<p class'),('li','<li>')]:
    n=len(re.findall(pat,b));print(tag,n)
print('tl divs',len(re.findall(r'<div class="tl"',b)),'ta-rows',b.count('ta-row"><td'),'heading spans',b.count('tl tl-h'))
print('tr',len(re.findall(r'<tr>',b)),'details',b.count('<details>'),'box+note',b.count('<div class="box">')+b.count('<div class="note">'))
print('ol li',len(re.findall(r'<li><b>"?[A-Z]',b)))
