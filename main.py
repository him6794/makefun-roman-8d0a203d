import os
I=os.environ.get('MAKEFUN_INPUT_DIR') or os.environ.get('INPUT_DIR') or '/input'
O=os.environ.get('MAKEFUN_OUTPUT_DIR') or os.environ.get('OUTPUT_DIR') or '/output'
P=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]
D={}
for v in range(1,4000):
    n='';x=v
    for a,s in P:
        while x>=a:n+=s;x-=a
    D[str(v)]=n;D[n]=str(v)
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
    if f.endswith('.in'):
        r=[]
        for l in open(I+'/'+f):
            t=l.strip()
            if t:r.append(D.get(t,'INVALID'))
        open(O+'/'+f[:-3]+'.out','w').write('\n'.join(r)+'\n' if r else '')
