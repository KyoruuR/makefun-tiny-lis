from bisect import*
import os
p='/input/'
i=os.listdir(p)[0]
w=map(int,open(p+i).read().split())
s=''
for _ in[0]*next(w):
 d=[]
 for _ in[0]*next(w):x=next(w);j=bisect_left(d,x);d[j:j+1]=x,
 s+=f'{len(d)}\n'
open('/output/'+i[:-2]+'out','w').write(s)
