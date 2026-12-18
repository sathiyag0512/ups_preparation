import re,sys
from html.parser import HTMLParser
sys.path.insert(0,'.')
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'12-constitutional-statutory-bodies-bilingual.html',encoding='utf-8').read()
s=open(D+'12-constitutional-statutory-bodies.html',encoding='utf-8').read()
s='\n'.join(l for l in s.split('\n') if 'class="ta" lang="ta"' not in l)
x=re.sub(r'<style>.*?</style>','',o,flags=re.S)
x=re.sub(r'<div class="bi-banner">.*?</div>\n','',x)
x=re.sub(r'<div class="tl" lang="ta">.*?</div>','',x,flags=re.S)
x=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',x)
x=re.sub(r'<tr class="ta-row">.*?</tr>','',x)
x=x.replace(' (தமிழ் + English)</title>','</title>')
x=x.rstrip('\n');s=s.rstrip('\n')
print('english identical:',x==s)
if x!=s:
    for i,(a,b) in enumerate(zip(x.split('\n'),s.split('\n'))):
        if a!=b: print(i,a[:100],'|',b[:100]);break
class P(HTMLParser):
    def __init__(s):super().__init__();s.st=[];s.err=0
    def handle_starttag(s,t,a):
        if t not in('meta','link','br','input'):s.st.append(t)
    def handle_endtag(s,t):
        if not s.st or s.st[-1]!=t:s.err+=1;print('mismatch',t,s.st[-3:])
        else:s.st.pop()
p=P();p.feed(o);print('balanced:',p.err==0 and not p.st,p.st)
print('p',len(re.findall(r'<p[ >]',s)),'li',len(re.findall(r'<li>',s)),'tr',len(re.findall(r'<tr>',s)))
print('tl divs',o.count('<div class="tl"'),'ta-rows',o.count('class="ta-row"'),'tl-h',o.count('tl-h" lang'))
