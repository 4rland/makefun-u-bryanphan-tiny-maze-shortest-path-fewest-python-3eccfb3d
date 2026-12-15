import os
try:c=os.chdir;c('/input')
except:c('input')
a=open(f:=os.listdir()[0]).read().split()[1:];q='../output/';os.makedirs(q,511,1);w=open(q+f[:-2]+'out','w').write
while a:
 R,W=map(int,a[:2]);W+=1;g='#'*W;g+='#'.join(a[2:R+2])+g;a=a[R+2:];e,s=map(g.find,'ES');v=q={s};d=0
 while q and e not in q:
  q={x+y for x in q for y in(1,-1,W,-W)if g[x+y]>'#'}-v;v|=q;d+=1
 w(f'{d if q else-1}\n')
