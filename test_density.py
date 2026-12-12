from density import *
from verify_density import verify
from copy import deepcopy
for n in range(3,40):
 for i in range(21):
  t=F(10+i,10)
  k,bits=generate(t,n)
  terms=read_gate(k,bits)
  check(max(j for j,h in terms)==n+1,'length')
  lo=F(int(t*2**(n+6))-5*64,2**(n+6))
  hi=F(int(t*2**(n+6))+5*64,2**(n+6))
  check(sign(terms,lo,4*n+64)>0 and sign(terms,hi,4*n+64)<0,'signs')
print('PASS 777 gate constructions')
for name in ('gates8.json','fine8.json'):
 for row in json.loads(Path(name).read_text()):
  check(row==certificate(row['target'],F(row['tolerance']),row['ambient']),'regeneration')
  verify(row)
print('PASS 11 examples regenerated and rechecked')
for field,value in [('target','1'),('pressure',['1','2']),('switch_bit',4),('active_bits',[0,3])]:
 bad=deepcopy(row)
 bad[field]=value
 try:verify(bad)
 except ValueError:continue
 raise AssertionError(field)
print('PASS 4 negative controls')
