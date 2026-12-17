import re,sys,glob,os
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'03-fundamental-rights.html'; OUT=D+'03-fundamental-rights-bilingual.html'
EX=D+'01-historical-background-making-bilingual.html'
W=os.path.dirname(os.path.abspath(__file__))
src=open(SRC,encoding='utf-8').read().split('\n')
ex=open(EX,encoding='utf-8').read().split('\n')
style='\n'.join(ex[1:7])  # .tl styles .. </style></head><body>
lines=[l for l in src if not l.startswith('<div class="ta" lang="ta">')]
head=lines[0].replace('<title>Fundamental Rights and Writs</title>','<title>Fundamental Rights and Writs (தமிழ் + English)</title>').replace('</head><body>','')
# style block in example starts at end of line1 (<style>) .. so rebuild
sty=ex[0][ex[0].index('<style>'):]+'\n'+'\n'.join(ex[1:7])
head=head+sty
banner='<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="03-fundamental-rights.html">Original (English only)</a> | <a href="index.html">Index</a></div>'
ta={}
for f in sorted(glob.glob(W+'/ta_fr_*.txt')):
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        n,t=l.split('|',1); assert int(n) not in ta,n; ta[int(n)]=t
units=[]  # (idx, english snippet)
def U(snip):
    units.append(re.sub(r'<[^>]+>','',snip)[:90]); return len(units)
out=[head,banner]; missing=[None]
def T(i,kind):
    if os.environ.get('DRY'): ta.setdefault(i,'X')
    if i not in ta: missing[0]=missing[0] or i; return None
    t=ta[i]
    return {'d':'<div class="tl" lang="ta">%s</div>'%t,'s':'<span class="tl tl-h" lang="ta">%s</span>'%t}[kind]
body=lines[1:]; i=0; in_ol=False; stop=False
def emit(s):
    out.append(s)
while i<len(body) and not stop:
    l=body[i]
    if l.startswith('<ol>'): in_ol=True
    if l.startswith('</ol>'): in_ol=False
    if l.startswith('<h1>'):
        emit(l+'<span class="tl tl-h" lang="ta">3. அடிப்படை உரிமைகள் (Part III, Arts 12–35) மற்றும் Writs</span>'); i+=1; continue
    m=re.match(r'<h([234])>(.*)</h\1>$',l)
    if m:
        n=U(m.group(2)); t=T(n,'s')
        if t is None: break
        emit(l+t); i+=1; continue
    if re.match(r'<p>.*</p>$',l):
        n=U(l); t=T(n,'d')
        if t is None: break
        emit(l+t); i+=1; continue
    if l.startswith('<tr>'):
        n=U(l); t=T(n,'d')
        if t is None: break
        c=len(re.findall(r'<t[dh][ >]',l))
        emit(l+'<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(c,ta[n])); i+=1; continue
    if l.startswith('<div class="') and re.match(r'<div class="(box|note|def|ex)',l):
        blk=[l]
        while not blk[-1].endswith('</div>'): i+=1; blk.append(body[i])
        n=U(' '.join(blk)); t=T(n,'d')
        if t is None: break
        blk[-1]=blk[-1][:-6]+t+'</div>'
        out.extend(blk); i+=1; continue
    if l.startswith('<li>'):
        if l.endswith('</li>') and '<details>' not in l:
            n=U(l); t=T(n,'d')
            if t is None: break
            emit(l[:-5]+t+'</li>'); i+=1; continue
        if not in_ol:  # li containing table
            n=U(l); t=T(n,'d')
            if t is None: break
            emit(l+t); i+=1; continue
        blk=[l]
        while not blk[-1].endswith('</li>'): i+=1; blk.append(body[i])
        qn=U(' '.join(blk[:-1])); an=U('ANS '+blk[-1])
        tq=T(qn,'d'); tan=T(an,'d')
        if tq is None or tan is None: break
        last=blk[-1]; assert last.startswith('<details>') and last.endswith('</details></li>'),last
        blk[-1]=tq+last[:-len('</details></li>')]+tan+'</details></li>'
        out.extend(blk); i+=1; continue
    emit(l); i+=1
complete = i>=len(body)
if not complete:
    out.append('<!-- PARTIAL: continue from unit %s -->\n</body></html>'%missing[0])
if not os.environ.get('DRY'): open(OUT,'w',encoding='utf-8').write('\n'.join(out)+'\n')
open(W+'/units_fr.txt','w',encoding='utf-8').write('\n'.join('%d\t%s'%(k+1,u) for k,u in enumerate(units))+'\n')
print('complete' if complete else 'partial', 'units seen',len(units),'tamil',len(ta),'missing',missing[0])
