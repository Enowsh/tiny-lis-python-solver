O=open
from bisect import*
from os import*
E=environ.get;d=E('MAKEFUN_INPUT_DIR','/input');f=listdir(d)[0]
a=map(int,O(d+'/'+f).read().split());r=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  x=next(a);j=bisect_left(t,x);t[j:j+1]=x,
 r+=str(len(t))+'\n'
O(E('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-3]+'.out','w').write(r)
