import re,sys,glob,os
D='/Users/sathiyamoorthg.vc/Documents/UPSC/08-Polity-Governance/'
SRC=D+'13-elections-rpa-parties.html'
EX=D+'01-historical-background-making-bilingual.html'
OUT=D+'13-elections-rpa-parties-bilingual.html'
T={}
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/t13/*.txt')):
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if '|' in ln and ln.startswith('L'):
            k,v=ln.split('|',1); T[k.strip()]=v.strip()
lines=open(SRC,encoding='utf-8').read().split('\n')
if lines[-1]=='': lines.pop()
ex=open(EX,encoding='utf-8').read()
style=re.search(r'<style>.*?</style>',ex,re.S).group(0)
def tl(n,k=''):
    key='L%d%s'%(n,k)
    if key not in T: raise KeyError(key)
    return T[key]
def conv(n,s):
    if s.startswith('<div class="ta"'): return None
    if n==1:
        s=s.replace('</title>',' (தமிழ் + English)</title>',1).replace('</head>',style+'</head>',1)
        return s+'\n<div class="bi-banner">இது இருமொழி (தமிழ் + English) நகல் – ஒவ்வொரு English பகுதிக்குப் பின் தமிழ் விளக்கம். This is the bilingual copy. <a href="13-elections-rpa-parties.html">Original (English only)</a> | <a href="index.html">Index</a></div>'
    if n==2 or s.strip()=='' : return s
    if re.match(r'<h[1-4]>',s): return s+'<span class="tl tl-h" lang="ta">%s</span>'%tl(n)
    if s.startswith('<tr>'):
        nc=len(re.findall(r'<t[hd][ >]',s))
        return s+'<tr class="ta-row"><td colspan=%d lang="ta">%s</td></tr>'%(nc,tl(n))
    if s.startswith('<li>'):
        assert s.endswith('</li>'); return s[:-5]+'<div class="tl" lang="ta">%s</div></li>'%tl(n)
    if s.startswith('<p'):
        m=re.match(r'(.*?</p>)(<details>.*</details>)?$',s)
        assert m,n
        r=m.group(1)+'<div class="tl" lang="ta">%s</div>'%tl(n)
        if m.group(2):
            d=m.group(2); r+=d[:-10]+'<div class="tl" lang="ta">%s</div></details>'%tl(n,'d')
        return r
    if s.endswith('</div>'):
        return s[:-6]+'<div class="tl" lang="ta">%s</div></div>'%tl(n)
    return s
def run(a,b):
    out=[]
    for n in range(a,b+1):
        r=conv(n,lines[n-1])
        if r is not None: out.append(r)
    txt='\n'.join(out)+'\n'
    open(OUT,'w' if a==1 else 'a',encoding='utf-8').write(txt)
    print('wrote',a,b)
if __name__=='__main__': run(int(sys.argv[1]),int(sys.argv[2]))
