import re,sys,os,glob
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'07-parliament.html'; OUT=D+'07-parliament-bilingual.html'
W=os.path.dirname(os.path.abspath(__file__))+'/t07/'
ref=open(D+'01-historical-background-making-bilingual.html',encoding='utf-8').read()
STYLE=re.search(r'<style>.*?</style>',ref,re.S).group(0)
lines=[l for l in open(SRC,encoding='utf-8').read().split('\n') if not l.startswith('<div class="ta"')]
def strip(s): return re.sub(r'<[^>]+>','',s)
# produce output items: list of (unit_id or None, text_before_tamil_insertion...) via closure
out=[]  # entries: ('raw',text) or ('unit',idx,kind,prefix_text,suffix_text)
units=[]
def unit(kind,eng): units.append((kind,eng)); return len(units)-1
i=0; n=len(lines)
while i<n:
    l=lines[i]
    if i==0:
        l=l.replace('</title>',' (தமிழ் + English)</title>').replace('<link rel="stylesheet" href="../assets/style.css">','<link rel="stylesheet" href="../assets/style.css">'+STYLE)
        l=l.replace('<body>','<body>\n<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="07-parliament.html">Original (English only)</a> | <a href="index.html">Index</a></div>')
        out.append(('raw',l)); i+=1; continue
    m=re.match(r'^(<h[123]>.*?</h[123]>)$',l)
    if m:
        u=unit('h',strip(l)); out.append(('raw',l)); out.append(('hu',u)); i+=1; continue
    if l.startswith('<p><a href="index.html">') or l.startswith('<p class="nav">'):
        u=unit('nav',strip(l)); out.append(('raw',l)); out.append(('div',u)); i+=1; continue
    if l.startswith('<div class="box">') or l.startswith('<div class="note">') or l.startswith('<div class="ex">'):
        j=i
        while not lines[j].endswith('</div>'): j+=1
        u=unit('box',strip(' '.join(lines[i:j+1])))
        for k in range(i,j): out.append(('raw',lines[k]))
        out.append(('ins',lines[j][:-6],u,'</div>')); i=j+1; continue
    if l.startswith('<tr>'):
        N=len(re.findall(r'<t[hd]',l))
        u=unit('tr',strip(l.replace('</td>',' | ').replace('</th>',' | '))); out.append(('raw',l)); out.append(('row',u,N)); i+=1; continue
    if l.lstrip().startswith('<li>'):
        if l.endswith('</li>'):
            u=unit('li',strip(l)); out.append(('ins',l[:-5],u,'</li>')); i+=1; continue
        if lines[i+1].lstrip().startswith('<ul>'):
            u=unit('li',strip(l)); out.append(('ins',l,u,'')); i+=1; continue
        j=i+1
        while not lines[j].endswith('</li>'): j+=1
        u=unit('li',strip(' '.join(lines[i:j+1])))
        for k in range(i,j): out.append(('raw',lines[k]))
        out.append(('ins',lines[j][:-5],u,'</li>')); i=j+1; continue
    if l.startswith('<p>') and l.endswith('</p>'):
        u=unit('p',strip(l)); out.append(('raw',l)); out.append(('div',u)); i+=1; continue
    out.append(('raw',l)); i+=1
T={}
for f in sorted(glob.glob(W+'t*.txt')):
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        k,v=ln.split(' ',1); T[int(k)]=v
if len(sys.argv)>1 and sys.argv[1]=='list':
    for k,(kind,e) in enumerate(units): print(k,kind,e[:70].replace('\n',' '))
    print(len(units)); sys.exit()
done=0
while done in T: done+=1
res=[]; complete=True
for e in out:
    t=e[0]
    if t=='raw': res.append(e[1]); continue
    u=e[2] if t=='ins' else e[1]
    if u>=done: complete=False; break
    tr=T[u]
    if t=='ins': res.append(e[1]+'<div class="tl" lang="ta">'+tr+'</div>'+e[3])
    elif t=='div': res.append('<div class="tl" lang="ta">'+tr+'</div>')
    elif t=='hu': res.append('<span class="tl tl-h" lang="ta">'+tr+'</span>')
    elif t=='row': res.append('<tr class="ta-row"><td colspan=%d>%s</td></tr>'%(e[2],tr))
if complete: res.append('')
else: res.append('<!-- PARTIAL -->')
open(OUT,'w',encoding='utf-8').write('\n'.join(res))
print('units',len(units),'translated',done,'complete',complete)
