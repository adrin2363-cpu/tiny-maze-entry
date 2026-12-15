import glob as G,os as O,sys as S
def f(b):
 t=b.split();n=int(t[0]);i=1;o=[]
 for _ in range(n):
  r,c=map(int,t[i:i+2]);i+=2;g=b''.join(t[i:i+r]);i+=r;s=g.index(b'S');e=g.index(b'E');w=v={s};d=0
  while e not in v and v:
   v={y for x in v for y in(x-c,x+c,x-1,x+1)if 0<=y<r*c and(y//c==x//c or y in(x-c,x+c))and g[y]!=35}-w;w|=v;d+=1
  o+=[str(d if e in v else-1)]
 return('\n'.join(o)+'\n').encode()
p=G.glob('/input/*.in');q=O.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
if p:
 O.makedirs(q,exist_ok=True)
 for x in p:
  y=q+'/'+O.path.basename(x)[:-3]+'.out';z=f(open(x,'rb').read())
  try:open(y,'wb').write(z)
  except OSError:
   if open(y,'rb').read()!=z:raise SystemExit(y)
else:S.stdout.buffer.write(f(S.stdin.buffer.read()))
