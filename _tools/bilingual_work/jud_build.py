import re, sys, os
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'09-judiciary.html'; OUT=D+'09-judiciary-bilingual.html'
W='/Users/sathiyamoorthg.vc/Documents/UPSC/_tools/bilingual_work/'
def load():
    L=open(SRC,encoding='utf-8').read().split('\n')
    return [l for l in L if not l.startswith('<div class="ta"')]
def units(L):
    """return list of (lineidx, kind) in order"""
    U=[];inbox=False
    for i,l in enumerate(L):
        if inbox:
            if l.rstrip().endswith('</div>'): U.append((i,'box')); inbox=False
            continue
        if re.match(r'<h[1-4]>',l): U.append((i,'h'))
        elif re.match(r'<div class="(box|note|ex)"',l):
            if l.rstrip().endswith('</div>'): U.append((i,'box'))
            else: inbox=True
        elif l.startswith('<li>'): U.append((i,'li'))
        elif l.startswith('<p class="nav"'): U.append((i,'nav'))
        elif l.startswith('<p><a href="index.html">'): U.append((i,'topnav'))
        elif l.startswith('<p>'):
            U.append((i,'p'))
            if '<details>' in l: U.append((i,'ans'))
        elif l.startswith('<tr>'): U.append((i,'tr'))
    return U
def short(L,i): return re.sub(r'<[^>]+>','',L[i])[:70]
def tamil():
    T={}
    for f in sorted(os.listdir(W)):
        if f.startswith('jud_ta_') and f.endswith('.txt'):
            for ln in open(W+f,encoding='utf-8'):
                ln=ln.rstrip('\n')
                if not ln.strip(): continue
                k,t=ln.split('|',1); T[int(k)]=t.strip()
    return T
def render_line(l,ts):
    # ts: list of (kind,tamil) for this line
    out=l
    for kind,t in ts:
        if kind=='h': out+='<span class="tl tl-h" lang="ta">%s</span>'%t
        elif kind=='box': out=out[:out.rindex('</div>')]+'<div class="tl" lang="ta">%s</div></div>'%t+out[out.rindex('</div>')+6:]
        elif kind=='li': k=out.rindex('</li>'); out=out[:k]+'<div class="tl" lang="ta">%s</div>'%t+out[k:]
        elif kind in('p','nav','topnav'): out+='<div class="tl" lang="ta">%s</div>'%t if kind!='p' else '' ; 
        elif kind=='tr': pass
    return out
def render(L,U,T,lo,hi):
    by={}
    for n,(i,k) in enumerate(U): by.setdefault(i,[]).append((n,k))
    res=[]
    for i,l in enumerate(L):
        if i not in by: res.append(l); continue
        items=by[i]; out=l
        for n,k in items:
            t=T[n]
            if k=='h': out+='<span class="tl tl-h" lang="ta">%s</span>'%t
            elif k=='box':
                j=out.rindex('</div>'); out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k=='li':
                j=out.rindex('</li>'); out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k in('nav','topnav'): out+='<div class="tl" lang="ta">%s</div>'%t
            elif k=='p':
                j=out.index('</p>')+4; out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k=='ans':
                j=out.rindex('</details>'); out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k=='tr':
                c=len(re.findall(r'<t[dh][ >]',l)); out+='<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(c,t)
        res.append((items[0][0],out))
        L[i]=out
    return L
HEAD='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Judiciary (தமிழ் + English)</title><link rel="stylesheet" href="../assets/style.css"><style>
.tl{background:#fff8e6;border-left:3px solid #e0a100;padding:.3em .7em;margin:.3em 0 .8em;font-family:"Noto Sans Tamil","Tamil Sangam MN",sans-serif;line-height:1.8;font-size:.97em}
.tl-h{display:block;font-size:.8em;font-weight:600;margin:.1em 0 .6em}
.ta-row td{background:#fff8e6;border-left:3px solid #e0a100;font-family:"Noto Sans Tamil","Tamil Sangam MN",sans-serif;line-height:1.8;font-size:.97em}
.bi-banner{background:#e8f1ff;border:1px solid #9bb8e8;padding:.5em .8em;margin:.5em 0 1em;border-radius:6px}
@media (prefers-color-scheme:dark){.tl,.ta-row td{background:#2b2410;color:#f1e6c4;border-left-color:#c58f00}.bi-banner{background:#14233d;border-color:#3b5a8f;color:#dbe6f7}}
</style></head><body>
<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="09-judiciary.html">Original (English only)</a> | <a href="index.html">Index</a></div>'''
def main():
    L=load(); U=units(L)
    if sys.argv[1]=='dump':
        for n,(i,k) in enumerate(U): print(n,k,i+1,short(L,i))
        return
    # chunk build: sections end after unit index hi; usage: build lo hi
    lo,hi=int(sys.argv[2]),int(sys.argv[3]); T=tamil()
    for n in range(lo,hi+1): assert n in T,'missing %d'%n
    first=lo==0; last=hi==len(U)-1
    by_line=[U[n][0] for n in range(len(U))]
    start=0 if first else by_line[lo]
    # attach preceding non-unit lines to this chunk: start at first line after previous unit line, skipping closers
    if not first:
        s=by_line[lo-1]+1 if by_line[lo-1]!=by_line[lo] else by_line[lo]
        while L[s].startswith('</') or not L[s].strip(): s+=1
        start=s
    end=len(L) if last else None
    if not last:
        e=by_line[hi+1] if by_line[hi+1]!=by_line[hi] else by_line[hi]+1
        # closers after last unit belong here
        e=by_line[hi]+1
        while L[e].startswith('</') or not L[e].strip(): e+=1
        end=e
    sub=dict((n,T[n]) for n in range(lo,hi+1))
    # render only units in range
    Lr=list(L); Ur=[(i,k) for (i,k) in U]
    by={}
    for n,(i,k) in enumerate(U):
        if lo<=n<=hi: by.setdefault(i,[]).append((n,k))
    for i,items in by.items():
        l=Lr[i];out=l
        for n,k in items:
            t=T[n]
            if k=='h': out+='<span class="tl tl-h" lang="ta">%s</span>'%t
            elif k=='box': j=out.rindex('</div>'); out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k=='li': j=out.rindex('</li>'); out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k in('nav','topnav'): out+='<div class="tl" lang="ta">%s</div>'%t
            elif k=='p': j=out.index('</p>')+4; out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k=='ans': j=out.rindex('</details>'); out=out[:j]+'<div class="tl" lang="ta">%s</div>'%t+out[j:]
            elif k=='tr':
                c=len(re.findall(r'<t[dh][ >]',l)); out+='<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(c,t)
        Lr[i]=out
    body='\n'.join(Lr[start:end])
    if last: body+='\n'
    if first:
        # drop original head line (line0) ; replace with HEAD ; line1 = top nav
        body=HEAD+'\n'+'\n'.join(Lr[1:end])
    mode='w' if first else 'a'
    if not first:
        body='\n'+body
    open(OUT,mode,encoding='utf-8').write(body)
    print('wrote units',lo,hi,'lines',start+1,end)
main()
