import re
from html.parser import HTMLParser
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'13-elections-rpa-parties.html',encoding='utf-8').read()
b=open(D+'13-elections-rpa-parties-bilingual.html',encoding='utf-8').read()
# original minus .ta lines
ol=[l for l in o.split('\n') if not l.startswith('<div class="ta"')]
# strip tamil from bilingual
b2=re.sub(r'<style>.*?</style>','',b,flags=re.S)
s=re.sub(r'<tr class="ta-row">.*?</tr>','',b2)
s=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',s)
s=re.sub(r'<div class="tl" lang="ta">.*?</div>','',s)
sl=s.split('\n')
# remove head diffs and banner
sl=[l for l in sl if not l.startswith('<div class="bi-banner"')]
sl[0]=sl[0].replace(' (தமிழ் + English)','',1)
sl[-1:]=[x for x in sl[-1:] if x!='']
ol2=ol[:]
while ol2 and ol2[-1]=='': ol2.pop()
while sl and sl[-1]=='': sl.pop()
# nav line Tamil-translated link text differs; compare ignoring line with class="nav"
ok=True
for i,(x,y) in enumerate(zip(ol2,sl)):
    if x!=y and 'class="nav"' not in x: print('DIFF',i+1,x[:80],'|',y[:80]); ok=False
print('lines',len(ol2),len(sl),'identical' if ok and len(ol2)==len(sl) else 'MISMATCH')
class P(HTMLParser):
    void={'br','meta','link','hr','img'}
    def __init__(s): super().__init__(); s.st=[]; s.err=0
    def handle_starttag(s,t,a):
        if t not in s.void: s.st.append(t)
    def handle_endtag(s,t):
        if t in s.void: return
        if s.st and s.st[-1]==t: s.st.pop()
        else: s.err+=1; print('unbalanced',t,s.st[-3:],s.getpos())
for name,txt in (('orig',o),('bi',b)):
    p=P(); p.feed(txt); print(name,'balanced' if not p.err and not p.st else ('ERR',p.err,p.st))
cnt=lambda pat:len(re.findall(pat,b))
print('p',cnt(r'<p[ >]'),'li',cnt(r'<li>'),'tr(non-ta)',cnt(r'<tr>'),'ta-row',cnt(r'<tr class="ta-row">'),'tl',cnt(r'<div class="tl" lang="ta">'),'tl-h',cnt(r'class="tl tl-h"'))
print('units total',cnt(r'<div class="tl" lang="ta">')+cnt(r'class="tl tl-h"')+cnt(r'<tr class="ta-row">'))
