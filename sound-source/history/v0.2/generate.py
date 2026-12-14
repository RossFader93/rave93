import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
from pathlib import Path
R=16000
rng=np.random.default_rng(1995)
root=60
specs=[('orbit', 'DEEP ORBIT', [0,7,14,15,22],3.5,0.8,'pad'),('horizon','BLUE HORIZON',[0,7,11,14,16],3.5,0.8,'pad'),('ghost','GHOST STATION',[0,7,12,14],3.5,0.8,'pad'),('warehouse','WAREHOUSE',[0,3,7,12],1.2,0,'stab'),('organ','RAVE ORGAN',[0,3,7,10],1.2,0,'stab')]
def low(x,fc): return sosfilt(butter(2,fc,fs=R,output='sos'),x,axis=0)
def make(name,intervals,dur,loop,kind):
    n=round(R*dur); t=np.arange(n)/R; y=np.zeros((n,2))
    for j,i in enumerate(intervals):
        f=261.625565*2**(i/12); amp=1/(1+j*.26)
        for k,det in enumerate([-17,-7,0,8,16] if kind=='pad' else [-12,0,12]):
            ff=f*2**(det/1200); phase=rng.uniform(0,2*np.pi); speed=rng.uniform(.10,.5); mod=rng.uniform(0,6.28)
            p=2*np.pi*ff*t+phase+.55*np.sin(2*np.pi*speed*t+mod)
            if name=='organ':
                a=np.sin(p)+.48*np.sin(2*p)+.3*np.sin(3*p)+.18*np.sin(4*p)+.12*np.sin(6*p)
            else:
                a=np.zeros(n)
                for h in range(1,min(21,int(6900/ff))+1):
                    if name=='horizon':
                        weight=(.42/h**1.3 + .50*np.exp(-((h*ff-950)/420)**2)/h**.4 + .23*np.exp(-((h*ff-2200)/650)**2)/h**.6)
                    elif name=='ghost': weight=(1/h**1.55 + .32*np.exp(-((h*ff-1250)/420)**2)/h**.65)
                    else: weight=1/h**(1.05 if kind=='pad' else .84)
                    a+=weight*np.sin(h*p + (0 if h==1 else rng.uniform(-.5,.5)))
                if kind=='pad': a+=.16*np.sin(p*.5+.5*np.sin(t*2.1+mod)) if j==0 else .09*np.sin(p*2+.7*np.sin(t*1.3+mod))
            motion=.72+.28*np.sin(2*np.pi*rng.uniform(.1,.38)*t+mod)
            pan=[-.88,-.45,0,.45,.88][k] if kind=='pad' else [-.75,0,.75][k]
            pan=np.clip(pan+.10*np.sin(t*1.3+mod),-1,1)
            y[:,0]+=a*amp*motion*np.sqrt((1-pan)/2)
            y[:,1]+=a*amp*motion*np.sqrt((1+pan)/2)
    y=low(y, 3100 if name=='ghost' else 4900 if kind=='pad' else 5900)
    if kind=='pad':
        noise=low(rng.normal(0,1,(n,2)),2300); noise-=low(noise,450)
        y+=noise*.12
        # slow opening with bright shimmer arriving after the onset
        y*= (.38+.62*(1-np.exp(-t/.32)))[:,None]
        # Short stereo chorus taps with fractional time-varying delay
        dry=y.copy(); idx=np.arange(n)
        for ch in range(2):
            for d,rate,ph,g in [(0.014,.24,ch*2.1,.35),(.026,.39,ch*3.1+.9,.22)]:
                pos=idx-R*(d+.0035*np.sin(2*np.pi*rate*t+ph)); y[:,ch]+=g*np.interp(pos,idx,dry[:,1-ch],left=0,right=0)
    else:
        y*=((1-np.exp(-t/.006))*(.75*np.exp(-t/.19)+.25*np.exp(-t/.48)))[:,None]
    # Baked diffuse stereo ambience: deterministic multi-tap reflections with damping
    dry=y.copy(); wet=np.zeros_like(y)
    for k in range(32):
        d=int(R*(.027+k*.025+rng.uniform(0,.015))); g=(.15 if kind=='pad' else .11)*np.exp(-k/13)*rng.uniform(.65,1)
        if d<n: wet[d:]+=dry[:-d, ::-1 if k%2 else 1]*g
    y+=low(wet,2800)
    if kind=='pad':
        y*=np.minimum(t/.025,1)[:,None]
        xf=int(.55*R); start=int(loop*R); w=.5-.5*np.cos(np.pi*np.arange(xf)/(xf-1))
        y[-xf:]=y[-xf:]*(1-w[:,None])+y[start-xf:start]*w[:,None]
    else:
        y*=np.minimum(t/.004,1)[:,None]; y[-int(.075*R):]*=np.linspace(1,0,int(.075*R))[:,None]
    y*=.90/max(np.max(np.abs(y)),1e-9)
    # Signed 8-bit PCM. No commercial ROM content.
    pcm=np.clip(np.round(y*127),-127,127).astype(np.int8)
    return pcm
p=Path(__file__).parent
parts=[]
for name,title,intervals,dur,loop,kind in specs:
    data=make(name,intervals,dur,loop,kind)
    a=data.ravel(); lines=['    '+','.join(map(str,a[i:i+32]))+',' for i in range(0,len(a),32)]
    parts.append('static const int8_t pcm_'+name+'['+str(len(a))+'] = {\n'+'\n'.join(lines)+'\n};\n')
    print(name,data.shape, 'RMS',np.sqrt(np.mean(data.astype(float)**2)), 'loop jump',data[-1].astype(int)-data[int(loop*R)].astype(int) if loop else '-')
    # Audition files use exact quantized PCM; kept outside archive except preview if desired.
    write(p/(name+'.wav'),R,data.astype(np.int16)*256)
(p/'pcm.inc').write_text('\n'.join(parts))
