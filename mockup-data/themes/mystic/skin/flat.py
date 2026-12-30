# Writes every ":is(a, b)" out in full, with the weight it had. A browser files a rule under the class or tag at its end; one that ends in a list it can't file, so it tries it on every element on the page
import re
def split(s, sep=','):
    o=[]; d=0; q=''; w=''
    for c in s:
        if q: w+=c; q='' if c==q else q; continue
        if c in '"\'': q=c
        elif c in '([': d+=1
        elif c in ')]': d-=1
        if c==sep and d==0: o.append(w.strip()); w=''
        else: w+=c
    return o+[w.strip()]
def inner(s,i):   # the text in the bracket that opens at i, and where it ends
    d=0; q=''
    for k in range(i,len(s)):
        c=s[k]
        if q: q='' if c==q else q; continue
        if c in '"\'': q=c
        elif c=='(': d+=1
        elif c==')':
            d-=1
            if d==0: return s[i+1:k],k
    raise ValueError(s)
def weight(s):
    a=b=c=0; 
    while True:
        m=re.search(r':(is|not|has|where|nth-child|nth-of-type|nth-last-child)\(',s)
        if not m: break
        t,k=inner(s,m.end()-1); n=m.group(1)
        if n in('is','not','has'): x=max(weight(y) for y in split(t)); a+=x[0]; b+=x[1]; c+=x[2]
        elif n!='where': b+=1
        s=s[:m.start()]+' '*0+s[k+1:]
    s,n=re.subn(r'\[[^\]]*\]','',s); b+=n; s,n=re.subn(r'::[\w-]+','',s); c+=n; s,n=re.subn(r'#[\w-]+','',s); a+=n; s,n=re.subn(r'\.[\w-]+','',s); b+=n; s,n=re.subn(r':[\w-]+','',s); b+=n; c+=len(re.findall(r'(?<![\w-])[a-zA-Z][\w-]*',s)); return a,b,c
def spread(s):
    i=0
    while True:
        m=re.search(r':is\(',s[i:])
        if not m: return [s]
        t,k=inner(s,i+m.end()-1); L=split(t)
        if len(L)>1 or not re.search(r'\s',t): break
        i=k
    W=[weight(x) for x in L]; top=max(W); st=i+m.start(); o=[]
    for x,w in zip(L,W):
        pre=s[:st]; glue=bool(pre) and not re.search(r'[\s>+~]$',pre)
        if glue and re.match(r'[a-zA-Z*]',x) or re.search(r'[\s>+~]',x) and glue: return [s]   # "a:is(b c)" can't be written out plainly
        y=pre+x+s[k+1:]; d=[top[j]-w[j] for j in range(3)]
        # the same total weight, whichever of them it was
        if any(d):
            if min(d)<0:   # lighter in one column than the heaviest, heavier in the next: only the first difference counts, so make that column equal and leave the rest
                f=next(j for j in range(3) if d[j]); d=[d[j] if j<=f else max(0,d[j]) for j in range(3)]
            R=re.search(r'\.(?:mystic|tva|hydra|wakanda)(?![\w-])',y)   # the theme's own class on the root takes the padding
            if not R: return [s]
            y=y[:R.end()]+':not(#z)'*d[0]+R.group(0)*d[1]+':not(z)'*d[2]+y[R.end():]
        o+=spread(y)
    return o
def flat(css):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S); out=[]; i=0; n0=n1=0
    for m in re.finditer(r'([^{};]*)\{',css):
        sel=m.group(1)
        if ':is(' not in sel or sel.strip().startswith('@'): continue
        L=[y for x in split(sel) for y in spread(x)]; n0+=1; n1+=len(L); out.append(css[i:m.start(1)]+'\n'+', '.join(L)+'{'); i=m.end()
    return ''.join(out)+css[i:]
