import re,sys,glob,os,html
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'14-governance-egovernance-civil-services.html'
OUT=D+'14-governance-egovernance-civil-services-bilingual.html'
W=os.path.dirname(os.path.abspath(__file__))+'/'
def stripped():
    s=open(SRC,encoding='utf-8').read()
    return re.sub(r'<div class="ta" lang="ta">.*?</div>\n?','',s,flags=re.S)
PAT=re.compile(r'(<h[1-4]>.*?</h[1-4]>)|(<p[ >].*?</p>)|(<li>.*?</li>)|(<tr>.*?</tr>)|(<div class="(?:box|note)">.*?</div>)|(<details>.*?</details>)',re.S)
def segs():
    s=stripped(); out=[]; pos=0
    for m in PAT.finditer(s):
        out.append(('lit',s[pos:m.start()])); k=m.lastindex; out.append((k,m.group(0))); pos=m.end()
    out.append(('lit',s[pos:])); return out
def tamil():
    t={}
    for f in sorted(glob.glob(W+'t14_*.txt')):
        for l in open(f,encoding='utf-8'):
            l=l.rstrip('\n')
            if '\t' in l:
                n,x=l.split('\t',1); t[int(n)]=x
    return t
def emit(k,e,n,t):
    x=t[n]
    if k==1:
        return e+'<span class="tl tl-h" lang="ta">%s</span>'%x
    if k==2: return e+'<div class="tl" lang="ta">%s</div>'%x
    if k==3: return e[:-5]+'<div class="tl" lang="ta">%s</div></li>'%x
    if k==4:
        c=len(re.findall(r'<t[dh]>',e)); return e+'<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(c,x)
    if k==5: return e[:-6]+'<div class="tl" lang="ta">%s</div></div>'%x
    if k==6: return e[:-10]+'<div class="tl" lang="ta">%s</div></details>'%x
HEAD=open(D+'01-historical-background-making-bilingual.html',encoding='utf-8').read().split('<div class="bi-banner">')[0]
def head():
    h=HEAD.replace('Historical Background, Constituent Assembly, Sources (தமிழ் + English)','Governance, RTI, Citizen Charters, e-Governance, Civil Services (தமிழ் + English)')
    return h+'<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="14-governance-egovernance-civil-services.html">Original (English only)</a> | <a href="index.html">Index</a></div>\n'
def units():
    return [(k,e) for k,e in segs() if k!='lit']
if __name__=='__main__':
    cmd=sys.argv[1]
    S=segs(); U=units()
    if cmd=='list':
        a,b=int(sys.argv[2]),int(sys.argv[3])
        for i,(k,e) in enumerate(U):
            if a<=i<b: print(i,k,re.sub(r'\s+',' ',e)[:int(sys.argv[4]) if len(sys.argv)>4 else 4000])
    if cmd=='build':
        a,b=int(sys.argv[2]),int(sys.argv[3]); t=tamil()
        # strip original head (up to <body>) on first part
        buf=''; n=0
        for k,e in S:
            if k=='lit':
                if n>=a and n<=b or (n==0 and a==0): pass
                buf+='\x00LIT'+e+'\x00'
            else:
                buf+='\x00UNIT%d\x00'%n+e+'\x00'; n+=1
        # simple approach: reconstruct pieces
        out='';n=0;pending=''
        for k,e in S:
            if k=='lit':
                pending=e
            else:
                if a<=n<b:
                    if n==a and a==0:
                        pending=pending.split('<body>',1)[1].lstrip('\n') if '<body>' in pending else pending
                        out+=head()
                    out+=pending+emit(k,e,n,t)
                n+=1; pending=''
        if b>=len(U): out+=pending
        mode='w' if a==0 else 'a'
        open(OUT,mode,encoding='utf-8').write(out)
        print('wrote',a,b)
