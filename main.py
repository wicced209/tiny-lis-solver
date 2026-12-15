from bisect import*
from glob import*
f=glob('/input/*')[0];a=[*map(int,open(f).read().split())];i=1;r=[]
for _ in[0]*a[0]:
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 r+=str(len(d)),
 i+=n
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(r))
