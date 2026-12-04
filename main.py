import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def W(s):return re.findall(r'\w+',s)
i=[f for f in os.listdir('/input')if f.endswith('.in')][0][:-3]
d=json.load(open('/input/'+i+'.in'))
m=d['message'];w={x.lower()for x in W(m)if len(x)>2};n=[]
c=''
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if any(x.lower()in w for x in W(t)if len(x)>2):
   n+=[x for x in W(t)if x!='I'and x[0].isupper()and x not in n]
 elif h[:11]=='companion: ':c=h[11:]
r=f"Oh {d['name']}, {M[d['mood']]}!"
if n:r+=f" I remember {', '.join(dict.fromkeys(n))}."
if c and[x.lower()for x in W(r)]==[x.lower()for x in W(c)]:r+=' always'
s=' '.join(x for x in W(m)if x!='I'and x[0].isupper())
open('/output/'+i+'.out','w').write(json.dumps({'reply':r,'remember':[s]if s else[]})+'\n')
