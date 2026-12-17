import re,sys
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'06-president-pm-council.html'; OUT=D+'06-president-pm-council-bilingual.html'
HEAD='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>President, Vice-President, Prime Minister, Council of Ministers (தமிழ் + English)</title><link rel="stylesheet" href="../assets/style.css"><style>
.tl{background:#fff8e6;border-left:3px solid #e0a100;padding:.3em .7em;margin:.3em 0 .8em;font-family:"Noto Sans Tamil","Tamil Sangam MN",sans-serif;line-height:1.8;font-size:.97em}
.tl-h{display:block;font-size:.8em;font-weight:600;margin:.1em 0 .6em}
.ta-row td{background:#fff8e6;border-left:3px solid #e0a100;font-family:"Noto Sans Tamil","Tamil Sangam MN",sans-serif;line-height:1.8;font-size:.97em}
.bi-banner{background:#e8f1ff;border:1px solid #9bb8e8;padding:.5em .8em;margin:.5em 0 1em;border-radius:6px}
@media (prefers-color-scheme:dark){.tl,.ta-row td{background:#2b2410;color:#f1e6c4;border-left-color:#c58f00}.bi-banner{background:#14233d;border-color:#3b5a8f;color:#dbe6f7}}
</style></head><body>
<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="06-president-pm-council.html">Original (English only)</a> | <a href="index.html">Index</a></div>
'''
def T(s): return '<div class="tl" lang="ta">%s</div>'%s
def units(a,b,tam,write):
    L=open(SRC,encoding='utf8').read().split('\n')
    out=[];i=a-1;n=0
    def nxt():
        nonlocal n
        if n>=len(tam): raise SystemExit('ran out of Tamil at line %d'%(i+1))
        n+=1; return tam[n-1].strip()
    while i<b:
        ln=L[i]
        if ln.startswith('<div class="ta"'): i+=1;continue
        m=re.match(r'<(h[1-4])>.*</\1>$',ln)
        if m: out.append(ln+'<span class="tl tl-h" lang="ta">%s</span>'%nxt())
        elif re.match(r'<tr>',ln):
            c=len(re.findall(r'<t[dh][ >]',ln))
            out.append(ln+'<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(c,nxt()))
        elif re.match(r'<div class="(box|note|ex)"',ln):
            j=i
            while not L[j].endswith('</div>'): j+=1
            blk=L[i:j+1]; blk[-1]=blk[-1][:-6]+T(nxt())+'</div>'
            out+=blk; i=j
        elif ln.startswith('<li>') and not ln.endswith('</li>'):
            out.append(ln+T(nxt()))
        elif ln.startswith('<details>'):
            out.append(ln.replace('</details>',T(nxt())+'</details>'))
        elif ln.startswith('<li>'):
            out.append(ln[:-5]+T(nxt())+'</li>')
        elif ln.startswith('<p class="nav">'):
            out.append(ln+T(nxt()))
        elif ln.startswith('<p>') and not ln.startswith('<p><a href="index.html"'):
            out.append(ln+T(nxt()))
        else: out.append(ln)
        i+=1
    return out,n
if __name__=='__main__':
    a,b,tf,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
    tam=[x for x in open(tf,encoding='utf8').read().split('\n@@\n') if x.strip()] if tf!='-' else []
    if mode=='count':
        # dry run with dummy
        tam=['x']*1000
        out,n=units(a,b,tam,False); print('units',n); sys.exit()
    out,n=units(a,b,tam,True)
    if n!=len(tam): raise SystemExit('unit mismatch: used %d given %d'%(n,len(tam)))
    txt='\n'.join(out)+'\n'
    if a==1:
        txt=txt.split('\n',1)[1]  # drop original head line
        txt=HEAD+txt
        open(OUT,'w',encoding='utf8').write(txt)
    else: open(OUT,'a',encoding='utf8').write(txt)
    print('wrote',n)
