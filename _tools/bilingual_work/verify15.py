import re
from html.parser import HTMLParser
o=open('15-emergency-pressure-groups.html',encoding='utf-8').read()
b=open('15-emergency-pressure-groups-bilingual.html',encoding='utf-8').read()
# strip tamil from bilingual
s=re.sub(r'<tr class="ta-row">.*?</tr>','',b)
s=re.sub(r'<span class="tl tl-h" lang="ta">.*?</span>','',s)
s=re.sub(r'<div class="tl" lang="ta">.*?</div>','',s)
body=lambda x:x[x.index('<body>'):]
o2=re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',o,flags=re.S)
s=re.sub(r'<div class="bi-banner">.*?</div>\n','',body(s)); o2=body(o2)
print('english identical:',s.strip()==o2.strip())
void={'meta','link','br'}
st=[];bad=0
class P(HTMLParser):
    def handle_starttag(s_,t,a):
        if t not in void: st.append(t)
    def handle_endtag(s_,t):
        global bad
        if not st or st.pop()!=t: bad+=1
P().feed(b);print('unbalanced:',bad,len(st))
print('tl divs',b.count('class="tl" lang'),'tl-h',b.count('tl tl-h'),'ta-rows',b.count('ta-row"'))
print('tr',len(re.findall(r'<tr>',b)),'orig tr',len(re.findall(r'<tr>',o)))
print('p',len(re.findall(r'<p>',o)),'li',len(re.findall(r'<li>',o)),'h',len(re.findall(r'<h[1-4]',o)),'details',o.count('<details>'))
