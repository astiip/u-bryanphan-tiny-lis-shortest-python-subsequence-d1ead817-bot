from bisect import*
from os import environ,listdir,makedirs
g=environ.get;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f=listdir(i)[0]
d=list(map(int,open(i+'/'+f).read().split()));j=1;r=[];b=bisect_left
for _ in[0]*d[0]:
 n=d[j];j+=1;t=[]
 for x in d[j:j+n]:k=b(t,x);t[k:k+1]=[x]
 j+=n;r+=str(len(t)),
makedirs(o,exist_ok=True);open(o+'/'+f[:-2]+'out','w').write('\n'.join(r))
