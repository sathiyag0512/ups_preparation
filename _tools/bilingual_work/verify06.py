import re
from html.parser import HTMLParser
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'06-president-pm-council.html',encoding='utf8').read()
b=open(D+'06-president-pm-council-bilingual.html',encoding='utf8').read()
# balance
V={'meta','link','br','input','img','hr'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in V: s.st.append(t)
    def handle_endtag(s,t):
        if t in V: return
        if not s.st or s.st[-1]!=t: s.err.append((t,s.getpos()))
        else: s.st.pop()
p=P();p.feed(b);print('balance errors',p.err[:3],'unclosed',p.st)
# strip Tamil from bilingual
s=re.sub(r'<tr class="ta-row">.*?</tr>','',b)
s=re.sub(r'<div class="tl" lang="ta">.*?</div>','',s,flags=re.S)
s=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',s)
# original minus ta blocks and head
o2=re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',o,flags=re.S)
body=lambda x:x.split('<body>',1)[1]
s2=body(s); o3=body(o2)
s2=re.sub(r'<div class="bi-banner">.*?</div>\n','',s2)
norm=lambda x:re.sub(r'\s+','',x)
print('english identical',norm(s2)==norm(o3))
print('units', len(re.findall(r'lang="ta"',b))-1-0)
print('p',len(re.findall(r'<p>',o)),'li',len(re.findall(r'<li>',o2)),'tr',len(re.findall(r'<tr>',o2)),'rows',len(re.findall('ta-row"',b)))
