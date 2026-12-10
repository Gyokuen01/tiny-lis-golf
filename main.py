from bisect import*
import os
i=os.listdir('/input')[0]
a=list(map(int,open('/input/'+i,'rb').read().split()))
p=1
o=''
b=bisect_left
for _ in range(a[0]):
 n=a[p]
 p+=1
 d=[]
 for v in a[p:p+n]:
  j=b(d,v)
  if j<len(d):d[j]=v
  else:d.append(v)
 p+=n
 o+=f'{len(d)}\n'
open('/output/'+i[:-2]+'out','w').write(o)
