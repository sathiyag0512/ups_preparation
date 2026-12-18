import re,html.parser,hashlib
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'09-judiciary.html',encoding='utf-8').read()
b=open(D+'09-judiciary-bilingual.html',encoding='utf-8').read()
# strip tamil
s=re.sub(r'<tr class="ta-row">.*?</tr>','',b)
s=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',s)
s=re.sub(r'<div class="tl" lang="ta">(?:(?!</div>).)*</div>','',s,flags=re.S)
ol=[l for l in o.split('\n') if not l.startswith('<div class="ta"')]
sl=s.split('\n')
# remove head/banner
i=sl.index('<p><a href="index.html">&larr; Polity and Governance index</a></p>')
sl=sl[i:]; ol=ol[1:]
print('english identical:',sl==ol)
if sl!=ol:
    for x,(p,q) in enumerate(zip(sl,ol)):
        if p!=q: print(x,p[:150],'\n',q[:150]);break
# tags balance
VOID={'meta','link','br','hr','img','input'}
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=0
    def handle_starttag(s,t,a):
        if t not in VOID: s.st.append(t)
    def handle_endtag(s,t):
        if t in VOID: return
        if s.st and s.st[-1]==t: s.st.pop()
        else: s.err+=1; print('mismatch',t,s.st[-3:])
p=P(); p.feed(b); print('unclosed',p.st,'errors',p.err)
for tag,cnt in [('p',None),('li',None),('tr',None)]: pass
print('p',len(re.findall(r'<p[ >]',o)),'li',len(re.findall(r'<li>',o)),'tr',len(re.findall(r'<tr>',o)))
print('tl divs',len(re.findall(r'<div class="tl"',b)),'tl-h',len(re.findall('tl tl-h',b)),'ta-row',len(re.findall('ta-row"',b)))
print('stray ta blocks',b.count('<div class="ta"'))
