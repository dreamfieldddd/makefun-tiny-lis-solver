import os
from bisect import*
p='/input/';f=os.listdir(p)[0]
a=[*map(int,open(p+f).read().split())]
i=1;o=''
while a[i:]:
 s=[]
 for x in a[i+1:i+1+a[i]]:j=bisect_left(s,x);s[j:j+1]=[x]
 i+=a[i]+1;o+=f'{len(s)}\n'
open('/output/'+f[:-2]+'out','w').write(o)
