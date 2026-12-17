import re, sys
SRC='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/15-emergency-pressure-groups.html'
OUT='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/15-emergency-pressure-groups-bilingual.html'
REF='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/01-historical-background-making-bilingual.html'
part, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
T={}
cur=None
for l in open(part,encoding='utf-8').read().split('\n'):
    m=re.match(r'@@ (\d+)$',l)
    if m: cur=int(m.group(1)); T[cur]=[]
    elif cur is not None and l.strip(): T[cur].append(l)
T={k:' '.join(v) for k,v in T.items()}
lines=open(SRC,encoding='utf-8').read().split('\n')
out=[]
if start==1:
    ref=open(REF,encoding='utf-8').read()
    style=ref[ref.index('<style>'):ref.index('</style>')+8]
    out.append('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Emergency, Pressure Groups, Miscellaneous (தமிழ் + English)</title><link rel="stylesheet" href="../assets/style.css">'+style+'</head><body>')
    out.append('<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="15-emergency-pressure-groups.html">Original (English only)</a> | <a href="index.html">Index</a></div>')
def tl(t): return '<div class="tl" lang="ta">%s</div>'%t
missing=[]
for n in range(start,end+1):
    L=lines[n-1]
    if n==1:
        continue  # head replaced
    if n==288 or (n==289 and not L): 
        out.append(L); continue
    if L.startswith('<div class="ta"'): continue
    t=T.get(n)
    if re.match(r'<h[1-4]',L):
        if t is None: missing.append(n)
        else: L=L+'<span class="tl tl-h" lang="ta">%s</span>'%t
    elif re.match(r'<tr>',L):
        if t is None: missing.append(n)
        else:
            c=len(re.findall(r'<t[dh][ >]',L)); L=L+'<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(c,t)
    elif L.startswith('<p class="nav"') or (L.startswith('<p>') and '</p>' in L):
        if t is None: missing.append(n)
        elif '<details>' in L:
            q,a=t.split('|||'); i=L.index('<details>'); j=L.rindex('</details>')
            L=L[:i].replace('</p>','</p>'+tl(q.strip()),1)+L[i:j]+tl(a.strip())+L[j:]
        else: L=L+tl(t)
    elif L.startswith('<li'):
        if t is None: missing.append(n)
        elif '</li>' in L:
            j=L.rindex('</li>'); L=L[:j]+tl(t)+L[j:]
        else: L=L+tl(t)
    elif L.startswith('<div class="note"') or (n==7):
        if t is None: missing.append(n)
        else: j=L.rindex('</div>'); L=L[:j]+tl(t)+L[j:]
    out.append(L)
if missing: print('MISSING',missing); sys.exit(1)
open(OUT,'w' if start==1 else 'a',encoding='utf-8').write('\n'.join(out)+'\n')
print('ok',start,end,len(T))
