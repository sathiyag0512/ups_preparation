import re,sys,os
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
W='/Users/sathiyamoorthg.vc/Documents/UPSC/_tools/bilingual_work/t04/'
SRC=D+'04-dpsp-fundamental-duties.html'
OUT=D+'04-dpsp-fundamental-duties-bilingual.html'
src=open(SRC,encoding='utf-8').read()
clean=re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',src,flags=re.S)
open(W+'clean.html','w',encoding='utf-8').write(clean)
head_old='<title>Directive Principles and Fundamental Duties</title><link rel="stylesheet" href="../assets/style.css"></head><body>\n'
assert head_old in clean
STYLE=open('/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/01-historical-background-making-bilingual.html',encoding='utf-8').read().split('</head><body>')[0]
st=STYLE[STYLE.index('<style>'):]+'</head><body>\n'
banner='<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="04-dpsp-fundamental-duties.html">Original (English only)</a> | <a href="index.html">Index</a></div>\n'
text=clean.replace(head_old,'<title>Directive Principles and Fundamental Duties (தமிழ் + English)</title><link rel="stylesheet" href="../assets/style.css">'+st+banner)
units=[]
def strip(s): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',s)).strip()
def ph(kind,snip,extra=''):
    i=len(units); units.append((kind,strip(snip)[:90])); return '\x00%d|%s|%s\x00'%(i,kind,extra)
pat=re.compile(r'(<h([1-4])>(.*?)</h\2>)|(<tr>(.*?)</tr>)|(<li>(.*?)</li>)|(<p>(.*?)</p>)|(<div class="(?:box|def|note|ex)">(.*?)</div>)',re.S)
def sub(m):
    if m.group(1): return m.group(1)+ph('h',m.group(3))
    if m.group(4):
        n=len(re.findall(r'<t[hd][ >]',m.group(5))); return m.group(4)+ph('row',m.group(5),n)
    if m.group(6):
        b=m.group(7)
        if '<details>' in b:
            b2=b.replace('<details>',ph('blk','Q: '+b)+'<details>',1)
            k=b2.rindex('</details>'); b2=b2[:k]+ph('blk','A: '+b[b.index('<details>'):])+b2[k:]
            return '<li>'+b2+'</li>'
        return '<li>'+b+ph('blk',b)+'</li>'
    if m.group(8): return m.group(8)+ph('blk',m.group(9))
    if m.group(10):
        s=m.group(10); return s[:-6]+ph('blk',m.group(11))+'</div>'
text=pat.sub(sub,text)
tam={}
for f in sorted(os.listdir(W)):
    if f.endswith('.txt'):
        for ln in open(W+f,encoding='utf-8'):
            ln=ln.rstrip('\n')
            if '::' in ln:
                a,b=ln.split('::',1)
                if a.strip().isdigit(): tam[int(a)]=b.strip()
if len(sys.argv)>1 and sys.argv[1]=='dump':
    for i,(k,s) in enumerate(units): print(i,k,s)
    sys.exit()
chunks=re.split(r'(?=\n<h[23]>)',text)
out=[];done=0;cnt=0
def fill(m):
    i,k,x=m.group(1),m.group(2),m.group(3); i=int(i)
    if i not in tam: raise KeyError(i)
    t=tam[i]
    if k=='h': return '<span class="tl tl-h" lang="ta">%s</span>'%t
    if k=='row': return '\n<tr class="ta-row"><td colspan=%s lang="ta">%s</td></tr>'%(x,t)
    return '<div class="tl" lang="ta">%s</div>'%t
ok=True
open(OUT,'w').close()
for c in chunks:
    try: r=re.sub(r'\x00(\d+)\|(\w+)\|([^\x00]*)\x00',fill,c)
    except KeyError as e:
        print('stopped at missing unit',e.args[0],'of',len(units)); ok=False; break
    cnt+=len(re.findall('\x00',c))//2
    open(OUT,'a',encoding='utf-8').write(r)
print('units total',len(units),'written',cnt,'complete',ok)
