from pathlib import Path
import numpy as np
from scipy.signal import resample_poly
import re
P=Path(__file__).parent;R=48000;rng=np.random.default_rng(42094)
def render(notes,waves,det,cut,dec,res,drive,ampdec,glide,pwm):
 t=np.arange(int(R*.43))/R;mix=np.zeros(len(t))
 for i,(note,w,d) in enumerate(zip(notes,waves,det)):
  f=261.625565*2**(note/12+d/1200);freq=f*2**((glide*np.exp(-t/.034)+.035*np.sin(2*np.pi*(.6+i*.19)*t+i))/12);phase=np.cumsum(freq)/R+rng.uniform(0,1);sig=np.zeros(len(t));width=.43+pwm*np.sin(2*np.pi*(2.4+i*.23)*t+i)
  for h in range(1,min(65,int(17000/max(freq)))+1):
   if w=='s':sig+=(-1)**(h+1)/h*np.sin(2*np.pi*h*phase)
   elif w=='p':sig+=np.sin(np.pi*h*width)/h*np.cos(2*np.pi*h*(phase-width/2))
   elif h%2:sig+=(-1)**((h-1)//2)/h**2*np.sin(2*np.pi*h*phase)
  mix+=sig*(1 if i<2 else .84)
 mix=np.tanh(mix*drive/2.6);fc=cut[0]+(cut[1]-cut[0])*np.exp(-t/dec);a=1-np.exp(-2*np.pi*fc/R);z=np.zeros(4);y=np.zeros(len(t))
 for j,x in enumerate(mix):
  u=np.tanh(x-res*z[3]);z[0]+=a[j]*(u-z[0])
  for k in range(1,4):z[k]+=a[j]*(np.tanh(z[k-1])-z[k])
  y[j]=z[3]
 y=np.tanh(y*2.1)*np.minimum(t/.0028,1)*(.83*np.exp(-t/ampdec)+.17*np.exp(-t/(ampdec*1.8)));y*=np.minimum((t[-1]-t)/.025,1);y=resample_poly(y,1,3);y*=.89/max(abs(y));return np.rint(y*32767).astype(np.int16)
patches=[('DARK PRESSURE',[0,3,7,12],'sspt',[-9,7,-5,11],(420,10500),.066,2.3,2.5,.145,0,.12),('HYPER CHORD',[0,7,10,15],'spss',[-13,6,11,-4],(550,12500),.045,1.6,3,.12,.4,.09),('LADDER BITE',[0,1,7,12],'psps',[-6,8,3,-12],(320,11500),.082,3.1,2.7,.15,0,.2),('PARA DUB',[0,3,7,10],'tpst',[-7,4,9,-11],(220,4800),.042,2.4,2,.14,0,.16),('DARKSIDE SWEEP',[0,6,12,19],'spsp',[-16,10,3,-4],(480,15000),.13,2.7,2.9,.18,-1.5,.15),('JUNCTION 94',[0,4,7,14],'sspt',[-12,12,-9,5],(750,12500),.06,1.3,2.6,.15,0,.12),('PULSE WARP',[0,0,12,19],'ppst',[-24,19,-7,9],(360,13000),.09,2.9,3.3,.17,3.2,.24),('SUB CIRCUIT',[-12,0,7,12],'tsps',[-4,10,-7,2],(260,8000),.053,2,3,.16,.2,.08)]
old=(P.parent/'jungle_v03_work'/'pcm.inc').read_text();prefix=old.split('static const uint8_t pcm_12[')[0];rows=[r.rstrip(',') for r in old.split('static const Patch patches[NP]={\n')[1].splitlines()[:12]];arrays=[];size=sum(int(n) for n in re.findall(r'pcm_\d+\[(\d+)\]',prefix))
for j,p in enumerate(patches,12):
 name,*args=p;x=render(*args);size+=x.nbytes;arrays.append(f'static const int16_t pcm_{j}[{len(x)}]={{\n'+'\n'.join(','.join(map(str,x[i:i+32]))+',' for i in range(0,len(x),32))+'\n};');rows.append(f'{{"{name}",(const uint8_t*)pcm_{j},{len(x)},0,1,0,28,100,{35 if j==15 else 23}}}');print(name,len(x),np.sqrt(np.mean(x.astype(float)**2)),flush=True)
(P/'bank.inc').write_text(prefix+'\n'.join(arrays)+'\nstatic const Patch patches[NP]={\n'+',\n'.join(rows)+'\n};\n');print('ROM bytes',size)
