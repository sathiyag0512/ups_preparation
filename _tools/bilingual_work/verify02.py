import re
from html.parser import HTMLParser
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'02-preamble-features-schedules.html',encoding='utf-8').read()
b=open(D+'02-preamble-features-schedules-bilingual.html',encoding='utf-8').read()
o2='\n'.join(l for l in o.split('\n') if not l.startswith('<div class="ta" lang="ta">'))
b2=re.sub(r'<tr class="ta-row">.*?</tr>\n?','',b)
b2=re.sub(r'<div class="tl" lang="ta">.*?</div>\n?','',b2)
b2=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',b2)
b2=b2.split('\n',2)[2]; o2=o2.split('\n',1)[1]
# normalise removed newline of standalone tl lines handled; compare
print('english identical:',b2.strip()==o2.strip())
if b2.strip()!=o2.strip():
    import difflib
    for l in list(difflib.unified_diff(o2.split('\n'),b2.split('\n'),lineterm=''))[:20]: print(l[:200])
V={'br','meta','link','img','hr'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in V: s.st.append(t)
    def handle_endtag(s,t):
        if t in V: return
        if not s.st or s.st[-1]!=t: s.err.append(t)
        else: s.st.pop()
p=P(); p.feed(b); print('unbalanced:',p.err[:5],p.st)
units=len(re.findall(r'class="tl"',b))+len(re.findall(r'class="tl tl-h"',b))+len(re.findall(r'ta-row',b))
print('tamil units',units)
for tag,pat in [('p',r'<p>'),('li',r'<li>'),('tr',r'<tr>'),('h',r'<h[1-6]>')]:
    print(tag,len(re.findall(pat,o)))
print('None in output:','>None<' in b)
print('tl',len(re.findall(r'class="tl"',b)),'h',len(re.findall('tl-h',b)),'rows',len(re.findall('ta-row',b)))
