# Tiny LIS: patience sorting, fewest bytes.
import os
from bisect import bisect_left as B
f=os.listdir('/input')[0]
a=list(map(int,open('/input/'+f).read().split()))
o=[];i=1
for _ in range(a[0]):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=B(t,x)
  if j==len(t):t.append(x)
  else:t[j]=x
 i+=n;o.append(str(len(t)))
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
