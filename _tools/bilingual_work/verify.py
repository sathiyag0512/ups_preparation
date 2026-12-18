import re,sys
sys.path.insert(0,'.')
from b05 import *
from html.parser import HTMLParser
o=open(OUT,encoding='utf-8').read()
# strip Tamil units
e=re.sub(r'<div class="tl" lang="ta">.*?</div>','',o,flags=re.S)
e=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',e,flags=re.S)
e=re.sub(r'\n<tr class="ta-row">.*?</tr>','',e,flags=re.S)
orig=stripped()
b=re.sub(r'<style>.*?</style>','',e,flags=re.S)
b=re.sub(r'<div class="bi-banner">.*?</div>\n','',b,flags=re.S)
b=b.replace('(தமிழ் + English)</title>','</title>').replace('Landmark Cases </title>','Landmark Cases</title>')
print('english identical:',b==orig)
if b!=orig:
    import difflib
    for l in list(difflib.unified_diff(orig.splitlines(),b.splitlines(),lineterm=''))[:10]:print(l[:150])
class P(HTMLParser):
    V={'br','meta','link','img','hr'}
    def __init__(s):super().__init__();s.st=[];s.err=[]
    def handle_starttag(s,t,a):
        if t not in s.V:s.st.append(t)
    def handle_endtag(s,t):
        if t in s.V:return
        if not s.st or s.st[-1]!=t:
            s.err.append((t,s.getpos()))
            if t in s.st:
                while s.st.pop()!=t:pass
        else:s.st.pop()
p=P();p.feed(o);print('unbalanced',p.err[:5],p.st)
print('tl units:',len(re.findall(r'class="tl[ "]',o))+len(re.findall(r'class="ta-row"',o)))
print('units (points):',len(points(orig)))
