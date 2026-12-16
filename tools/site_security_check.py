# usage: python3 -I site_security_check.py /path/to/binaindex-site   (full clone; read-only). Prints only findings + a summary.
import subprocess as S,re,os,hashlib,sys
os.chdir(sys.argv[1])
def sh(c): return S.run(c,shell=True,capture_output=True,text=True).stdout
F=sh('git ls-files').split('\n')[:-1];H=[f for f in F if f.endswith('.html')]
SEC=re.compile(r'(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|sk[-_](?:live|ant|proj|test)?[-_A-Za-z0-9]{24,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[baprs]-[\w-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|eyJ[\w-]{15,}\.eyJ[\w-]{15,}|(?:password|passwd|secret|api[_-]?key|token)["\']?\s*[:=]\s*["\'][^"\']{8,}["\'])',re.I)
for f in F:
    if re.search(r'\.(png|jpg|woff2|ico)$',f): continue
    for m in SEC.finditer(open(f,encoding='utf-8',errors='ignore').read()): print('SECRET?',f,m[0][:14]+'…')
n=0
for c in sh('git rev-list --all').split():
    n+=1
    for l in sh(f'git show {c} --format= -U0 -- . ":(exclude)*.png" ":(exclude)*.jpg" ":(exclude)*.woff2"').split('\n'):
        m=SEC.search(l)
        if m and l[:1] in '+-' : print('HISTORY SECRET?',c[:7],m[0][:14]+'…')
ext=set();out={};csp={};ref=0
for f in H:
    t=open(f,encoding='utf-8').read()
    for a,b in re.findall(r'<script\b([^>]*)>(.*?)</script>',t,re.S|re.I):
        s=re.search(r'src="([^"]+)"',a)
        if s and re.match(r'(https?:)?//',s[1]): ext.add(s[1]);
        if not s and 'ld+json' not in a and b.strip(): print('INLINE JS',f)
    if re.search(r'<[^>]+\son\w+\s*=',re.sub(r'<script.*?</script>','',t,flags=re.S)): print('ON-HANDLER',f)
    if re.search(r'<iframe|<object|<embed|<form[^>]+action="http',t,re.I): print('EMBED/FORM',f)
    if 'javascript:' in t: print('JSURL',f)
    for a in re.findall(r'<a\b[^>]*target="_blank"[^>]*>',t):
        if 'noopener' not in a: print('NOOPENER',f,a[:100])
    if re.search(r'(?:src|href)="http://',t): print('HTTP',f)
    c=re.search(r'Content-Security-Policy" content="([^"]+)"',t); k=hashlib.md5(c[1].encode()).hexdigest()[:6] if c else 'NONE'; csp.setdefault(k,[]).append(f)
    for d in re.findall(r'href="https?://([^/"]+)',t): out[d]=out.get(d,0)+1
print('commits scanned',n,'ext scripts',ext);print('CSP',{k:(len(v),v[:3]) for k,v in csp.items()})
print('odd files',[f for f in F if re.search(r'(^|/)\.env|\.(zip|bak|sql|pem|key|log|py|sh|md|map)$',f,re.I)])
print('domains',sorted(out))
for f in ['assets/app.js','sw.js','assets/data.js']:
    t=open(f).read();print(f,{k:len(re.findall(k,t)) for k in [r'\beval\(',r'new Function',r'document\.write',r'innerHTML',r'insertAdjacentHTML',r'localStorage',r'document\.cookie',r'location\.(?:search|hash)',r'createElement\(.script']},set(re.findall(r'https?://([^/\'" ]+)',t)) if f!='assets/data.js' else '')
print(sh("git log -15 --format='%h %ci %an | %s'"))
