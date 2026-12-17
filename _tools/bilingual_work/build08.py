import re,sys,glob,os
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'08-state-government-ut.html'; OUT=D+'08-state-government-ut-bilingual.html'
EX=D+'01-historical-background-making-bilingual.html'
here=os.path.dirname(os.path.abspath(__file__))
T={}
for f in sorted(glob.glob(here+'/t08_*.py')):
    exec(open(f,encoding='utf-8').read())
lines=open(SRC,encoding='utf-8').read().split('\n')
a,b=int(sys.argv[1]),int(sys.argv[2])
def tl(t): return '<div class="tl" lang="ta">%s</div>'%t
out=[];units=0;missing=[]
for n in range(a,b+1):
    l=lines[n-1]
    if l.startswith('<div class="ta"'): continue
    if n==1:
        ex=open(EX,encoding='utf-8').read().split('\n')
        h=ex[:7]
        h[0]=re.sub(r'<title>.*?</title>','<title>State Government, Governor, State Legislature and Union Territories (தமிழ் + English)</title>',h[0])
        out+=h
        out.append(ex[7].replace('01-historical-background-making.html','08-state-government-ut.html'))
        continue
    if n==2 and False: pass
    m=re.match(r'<h([1-4])[ >]',l)
    t=T.get(n)
    if m:
        if t: units+=1; l+='<span class="tl tl-h" lang="ta">%s</span>'%t
        else: missing.append(n)
        out.append(l); continue
    if l.startswith('<tr>'):
        c=len(re.findall(r'<t[dh][ >]',l))
        out.append(l)
        if t: units+=1; out.append('<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(c,t))
        else: missing.append(n)
        continue
    if t is None:
        if (l.startswith('<li') and l.endswith('</li>')) or (l.startswith('<p') and not l.startswith('<p class="nav"') and 'href="index' not in l) or l.startswith('<details') or (l.startswith('<div') and l.endswith('</div>')):
            if n not in (0,): missing.append(n)
        out.append(l); continue
    units+=1
    if l.startswith('<details'):
        l=l.replace('</details>',tl(t)+'</details>')
    elif l.endswith('</li>') or l.endswith('</div>'):
        k=l.rindex('</')
        l=l[:k]+tl(t)+l[k:]
    else:
        l=l+tl(t)
    out.append(l)
out=[x for x in out if x is not None]
open(OUT,'w' if a==1 else 'a',encoding='utf-8').write('\n'.join(out)+('\n' if b<len(lines) else ''))
print('units',units,'missing',missing)
