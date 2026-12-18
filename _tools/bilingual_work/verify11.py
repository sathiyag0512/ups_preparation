import re,sys
from html.parser import HTMLParser
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
o=open(D+'11-panchayats-municipalities.html',encoding='utf-8').read()
o=re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',o,flags=re.S)
b=open(D+'11-panchayats-municipalities-bilingual.html',encoding='utf-8').read()
nt=len(re.findall(r'class="tl[ "]|class="ta-row"',b))
s=re.sub(r'<div class="tl" lang="ta">.*?</div>','',b,flags=re.S)
s=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',s)
s=re.sub(r'<tr class="ta-row">.*?</tr>','',s,flags=re.S)
s=re.sub(r'<div class="bi-banner">.*?</div>\n','',s,flags=re.S)
h=re.search(r'<title>.*?</head>',s,re.S).group(0); s=s.replace(h,'<title>Panchayats and Municipalities</title><link rel="stylesheet" href="../assets/style.css"></head>')
print('english identical:',s==o)
class P(HTMLParser):
    def __init__(s):super().__init__();s.st=[];s.err=0
    def handle_starttag(s,t,a):
        if t not in('meta','link','br','col'):s.st.append(t)
    def handle_endtag(s,t):
        if not s.st or s.st.pop()!=t:s.err+=1
p=P();p.feed(b);print('unbalanced',p.err,len(p.st))
print('tamil units',nt)
print('li',b.count('<li>'),'tr',b.count('<tr>'),'rows',b.count('ta-row"'))
