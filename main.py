import os
os.chdir('/input');f=os.listdir()[0];a=open(f).read().split();n=lambda:int(a.pop(0));o=open('/output/'+f[:-2]+'out','w')
for _ in' '*n():
 R,w=n(),n()+1;g='#'.join(map(a.pop,[0]*R))+'#'*w
 q=[g.find('S')];d=[c<'$'for c in g]
 for x in q:
  for y in(x-1,x+1,x-w,x+w):
   if not d[y]:d[y]=d[x]+1;q.append(y)
 print(d[g.find('E')]or-1,file=o)