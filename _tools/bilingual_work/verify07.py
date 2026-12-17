import re
from html.parser import HTMLParser
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'07-parliament.html',encoding='utf-8').read()
b=open(D+'07-parliament-bilingual.html',encoding='utf-8').read()
class P(HTMLParser):
    V={'meta','link','br','hr','img','input'}
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in s.V: s.st.append(t)
    def handle_endtag(s,t):
        if t in s.V: return
        if not s.st or s.st[-1]!=t: s.err.append((t,s.getpos(),s.st[-3:]))
        else: s.st.pop()
p=P(); p.feed(b); print('unbalanced',p.err[:3],p.st)
# strip tamil
x=re.sub(r'<div class="tl" lang="ta">.*?</div>','',b,flags=re.S)
x=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',x)
x=re.sub(r'<tr class="ta-row">.*?</tr>\n?','',x)
x=re.sub(r'\n<div class="bi-banner">.*?</div>','',x,flags=re.S)
x=re.sub(r'<style>.*?</style>','',x,flags=re.S).replace(' (தமிழ் + English)','')
oo=re.sub(r'<div class="ta".*?</div>\n','',o)
norm=lambda s:re.sub(r'\s+','',s)
print('english identical',norm(x)==norm(oo))
if norm(x)!=norm(oo):
    a,c=norm(x),norm(oo)
    i=next(i for i in range(min(len(a),len(c))) if a[i]!=c[i]); print(a[i-80:i+80]); print(c[i-80:i+80])
en=lambda s,t:len(re.findall(t,s))
print('li',en(oo,'<li>'),'tl in li', en(b,r'<div class="tl" lang="ta">'))
print('tr',en(oo,'<tr>'),'ta-row',en(b,'ta-row"'))
print('tamil units',en(b,'lang="ta"'))
