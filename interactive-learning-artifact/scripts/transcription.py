import re,sys
STOP=set("the a an and or of to in on for is are was were be been it its this that these those with as by at from which who whom whose than then so such not no but if into over under about can could would should will may might must do does did has have had their there they them he she his her we our you your i one also more most very just only other some any each all both".split())
def toks(s): return [w for w in re.findall(r"[a-z0-9%$.]+",s.lower()) if w not in STOP and len(w)>2]
def sents(t):
    t=re.sub(r'-\n','',t); t=re.sub(r'\s+',' ',t)
    return [s for s in re.split(r'(?<=[.!?])\s+',t) if len(toks(s))>=6]
def body_text(html):
    h=re.sub(r'<script.*?</script>|<style.*?</style>','',html,flags=re.S)
    units=re.findall(r'<section\b[^>]*\bid="u\d+"[^>]*>(.*?)</section>',h,re.S)
    b=' '.join(units); b=re.sub(r'<details.*?</details>',' ',b,flags=re.S)
    b=re.sub(r'<svg.*?</svg>',' ',b,flags=re.S)
    return re.sub(r'<[^>]+>',' ',b)
def measure(src,html,thr=0.5):
    S=sents(src); B=sents(body_text(html)); St=[set(toks(s)) for s in S]
    matched=[];hits=set()
    for b in B:
        bt=set(toks(b)); best,bi=0,-1
        for i,st in enumerate(St):
            o=len(bt&st)/len(bt)
            if o>best: best,bi=o,i
        if best>=thr: matched.append(bi); hits.add(bi)
    n=len(matched)
    if n>2:
        import statistics
        r=sorted(range(n),key=lambda i:matched[i]); rank=[0]*n
        for k,i in enumerate(r): rank[i]=k
        d=sum((i-rank[i])**2 for i in range(n)); rho=1-6*d/(n*(n*n-1))
    else: rho=0
    import html as _h
    body=re.sub(r'\s+',' ',_h.unescape(body_text(html)))
    # curly AND straight double quotes (2026-09-29: straight quotes were not counted)
    qs=[a or b for a,b in re.findall(r'“([^”]{2,})”|"([^"]{2,})"',body)]
    qw=sum(len(q.split()) for q in qs); bw=max(1,len(body.split()))
    long_q=sum(1 for q in qs if len(q.split())>=9)
    return dict(quotes=len(qs),long_quotes=long_q,quoted_word_share=round(qw/bw,3),src_sents=len(S),body_sents=len(B),body_matched=round(n/max(1,len(B)),2),src_covered=round(len(hits)/max(1,len(S)),2),order_rho=round(rho,2))
if __name__=='__main__':
    print(measure(open(sys.argv[1]).read(),open(sys.argv[2]).read()))
