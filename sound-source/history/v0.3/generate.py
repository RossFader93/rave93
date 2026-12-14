import numpy as np
from pathlib import Path
from scipy.signal import butter,sosfilt
import legacy_generator as old
P=Path(__file__).parent; R=16000; rng=np.random.default_rng(1994)
pads=[('DEEP ORBIT','orbit',[0,7,14,15,22]),('BLUE HORIZON','horizon',[0,7,11,14,16]),('GHOST STATION','ghost',[0,7,12,14]),('PACIFIC DAWN','string',[0,7,11,14,19]),('LIQUID SKY','glass',[0,7,14,15,19]),('ANGEL DUST','choir',[0,7,12,15,22]),('DEEP CURRENT','dark',[0,7,12,14,17]),('POLAR LIGHT','bell',[0,7,11,14,18]),('NIGHT FLIGHT','warm',[0,3,7,10,14]),('VHS DREAM','vhs',[0,7,12,16,23]),('RAIN FOREST','air',[0,5,7,12,14]),('AFTERGLOW','choir2',[0,7,11,16,21])]
stabs=[('WAREHOUSE','saw',[0,3,7,12]),('RAVE ORGAN','organ',[0,3,7,10]),('HOOVER 92','hoover',[0,7,12]),('ORCHESTRA HIT','orch',[0,7,12,15,19]),('BELGIAN STAB','brass',[0,3,7,12]),('DETROIT CHORD','fm',[0,3,7,10,14]),('PIANO RUSH','piano',[0,4,7,12]),('DARKSIDE','darkstab',[0,1,7,12]),('ACID RAVE','acid',[0,7,12]),('HARDCORE BRASS','brass2',[0,7,12,19]),('EUPHORIA','sawbright',[0,4,7,11]),('MENTASM STYLE','hoover2',[0,12]),('UK PIANO','piano',[0,3,7,14]),('JUNGLE JAZZ','ep',[0,3,7,10,14]),('METAL FACTORY','metal',[0,7,13]),('DUB CHORD','dub',[0,3,7,10]),('VOCAL RUSH','vocal',[0,7,12]),('HYPER ORGAN','organ2',[0,5,7,12]),('RAVE SIREN','siren',[0,7]),('SUB STAB','sub',[0,3,7])]
STEPS=[7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,20350,22385,24623,27086,29794,32767]
IDX=[-1,-1,-1,-1,2,4,6,8]
def filt(x,fc,kind='lowpass'): return sosfilt(butter(2,fc,fs=R,output='sos',btype=kind),x,axis=0)
def osc(p,f,kind):
    a=np.zeros_like(p)
    if kind in ['glass','bell','fm','metal','ep']:
        rat,depth={'glass':(2.01,1.5),'bell':(2.71,1.15),'fm':(2,2.8),'metal':(3.42,2.7),'ep':(1,1.3)}[kind];return np.sin(p+depth*np.sin(rat*p))+.26*np.sin(p*2)
    for h in range(1,min(28,int(6500/f))+1):
        hz=h*f
        if kind.startswith('choir') or kind=='vocal': w=.22/h**1.25+.9*np.exp(-((hz-(800 if kind!='choir2' else 550))/340)**2)/h**.5+.42*np.exp(-((hz-2300)/500)**2)/h**.65
        elif kind in ['organ','organ2']: w={1:1,2:.72,3:.46,4:.26,5:.18,6:.32,8:.19}.get(h,0)*(1.5 if kind=='organ2' and h in [2,3,6] else 1)
        elif kind.startswith('hoover'): w=(1/h**.74)*(1+.7*np.sin(h*(.55 if kind=='hoover' else .9)))
        elif kind in ['brass','brass2','orch']: w=(1/h**.70)*(.5+.9*np.exp(-((hz-1500)/800)**2))
        elif kind=='piano': w=(1/h**.92)*np.exp(-h*.045)
        elif kind in ['dark','warm','sub','dub']: w=1/h**(1.5 if kind!='sub' else 2.0)
        elif kind in ['air','string','vhs']: w=1/h**1.18
        elif kind=='acid': w=(1/h**.72)*(1 if h%2 else .32)
        else: w=1/h**.78
        a+=w*np.sin(h*p)
    return a

def render(kind,chord,dur,ch,pad):
    n=int(dur*R);t=np.arange(n)/R;y=np.zeros((n,2))
    for j,note in enumerate(chord):
        f=261.625565*2**(note/12);amp=1/(1+j*.22)
        dets=[-22,-10,0,10,22] if pad else ([-32,-15,0,15,32] if kind.startswith('hoover') else [-12,0,12])
        for k,d in enumerate(dets):
            ff=f*2**(d/1200);ph=rng.uniform(0,2*np.pi) if pad else rng.uniform(-.3,.3);p=2*np.pi*ff*t+ph
            if pad:p+=.8*np.sin(2*np.pi*rng.uniform(.3,.85)*t+ph)+(.4*np.sin(2*np.pi*4.8*t+ph) if kind=='vhs' else 0)
            if kind.startswith('hoover'):p+=2*np.pi*ff*.018*(1-np.exp(-t/.035))+.9*np.sin(2*np.pi*6*t+ph)
            if kind in ['orch','brass','brass2']:p+=2*np.pi*ff*.003*(1-np.exp(-t/.018))
            if kind=='siren':p+=2*np.pi*ff*.09*(t-.07*(1-np.exp(-t/.07)))
            a=osc(p,ff,kind)
            if kind in ['piano','ep']:a+=.33*np.sin(2.004*p)*np.exp(-t/.045)
            if kind=='sub' and j==0:a+=.8*np.sin(p*.5)
            if pad:a*=.76+.24*np.sin(2*np.pi*rng.uniform(.4,.9)*t+ph)
            pan=np.linspace(-.87,.87,len(dets))[k];y[:,0]+=a*amp*np.sqrt((1-pan)/2);y[:,1]+=a*amp*np.sqrt((1+pan)/2)
    y/=max(np.max(np.abs(y)),1e-9)
    if pad:
        y=filt(y,{'dark':1800,'vhs':2600,'choir':3900,'choir2':3700,'bell':4700}.get(kind,4800));noise=filt(rng.normal(0,1,(n,2)),3400)
        if kind in ['air','vhs','choir','choir2']:y+=.035*noise
        y*=(.55+.45*(1-np.exp(-t/.16)))[:,None];dry=y.copy();idx=np.arange(n)
        for c in range(2):
            for d,rate,g in [(.014,.55,.36),(.029,.73,.27)]:y[:,c]+=g*np.interp(idx-R*(d+.003*np.sin(2*np.pi*rate*t+c*2.4)),idx,dry[:,1-c],left=0,right=0)
        dry=y.copy()
        for k in range(15):
            d=int(R*(.03+k*.027));y[d:]+=dry[:-d,::-1 if k%2 else 1]*(.13*np.exp(-k/7))
        y*=np.minimum(t/.012,1)[:,None];start=4800;xf=3520;w=.5-.5*np.cos(np.pi*np.arange(xf)/(xf-1));y[-xf:]=y[-xf:]*(1-w[:,None])+y[start-xf:start]*w[:,None]
    else:
        hi=filt(y,5800);lo=filt(y,{'dub':850,'sub':1000,'darkstab':1800,'acid':1600}.get(kind,2600));y=lo+(hi-lo)*np.exp(-t/.055)[:,None]
        if kind=='acid':
            for fc,center in [(3800,.008),(2200,.04),(1100,.10),(650,.19)]:y+=filt(y,[fc*.77,fc*1.23],'bandpass')*(1.8*np.exp(-((t-center)/.048)**2))[:,None]
        if kind in ['orch','brass','brass2','piano','sawbright','metal']:y+=.17*filt(rng.normal(0,1,(n,2)),[1300,6500],'bandpass')*np.exp(-t/.018)[:,None]
        decay={'piano':.20,'ep':.24,'dub':.24,'hoover':.24,'hoover2':.23,'siren':.24,'orch':.20}.get(kind,.14)
        y=np.tanh(y*2.8)*((1-np.exp(-t/.0018))*(.72*np.exp(-t/decay)+.28*np.exp(-t/(decay*1.8))))[:,None];dry=y.copy()
        for d,g in ([(1312,.24),(2624,.11)] if kind=='dub' else [(288,.12)]):y[d:]+=dry[:-d,::-1]*g
        y*=np.minimum(t/.001,1)[:,None];y[-480:]*=np.linspace(1,0,480)[:,None]
    if ch==1:y=y.mean(axis=1,keepdims=True)
    y*=.92/max(np.max(np.abs(y)),1e-9);return np.round(y*32767).astype(np.int16)

def encode(data):
    out=bytearray();n,ch=data.shape
    for i in range(0,n,64):
        for c in range(ch):
            x=data[i:i+64,c].astype(int).tolist();x += [x[-1]]*(64-len(x));pred=x[0];ind=min(range(89),key=lambda j:abs(STEPS[j]-max(7,abs(x[1]-pred)*2//3)))
            out.extend((pred&255,(pred>>8)&255,ind,0));codes=[]
            for target in x[1:]:
                step=STEPS[ind];diff=target-pred;code=8 if diff<0 else 0;d=abs(diff);delta=step>>3
                for bit,val in [(4,step),(2,step>>1),(1,step>>2)]:
                    if d>=val:code|=bit;d-=val;delta+=val
                pred=max(-32768,min(32767,pred+(-delta if code&8 else delta)));ind=max(0,min(88,ind+IDX[code&7]));codes.append(code)
            codes.append(0);out.extend(codes[k]|(codes[k+1]<<4) for k in range(0,64,2))
    return out

def c_array(j,b):return f'static const uint8_t pcm_{j}[{len(b)}]={{\n'+'\n'.join(' '+','.join(map(str,b[i:i+32]))+',' for i in range(0,len(b),32))+'\n};'
def main():
    arrays=[];rows=[];total=0
    for j,(name,kind,chord) in enumerate(pads+stabs):
        pad=j<12;ch=2 if pad or kind in ['hoover','hoover2','orch','dub'] else 1;dur=(3.5 if j<3 else 1.25) if pad else (.52 if ch==2 else .44)
        if j<3:data=old.make(kind,chord,dur,.8,'pad').astype(np.int16)*256;loop=12800;knobs=[(35,76,83,42),(42,85,90,45),(48,88,69,49)][j]
        else:data=render(kind,chord,dur,ch,pad);loop=4800 if pad else 0;knobs=(32,80,85,46) if pad else (0,40,100,12)
        blob=encode(data);total+=len(blob);arrays.append(c_array(j,blob));rows.append(f' {{"{name}",pcm_{j},{len(data)},{loop},{ch},'+','.join(map(str,knobs))+'}');print(name,len(blob),flush=True)
    (P/'pcm.inc').write_text('\n'.join(arrays)+'\nstatic const Patch patches[NP]={\n'+',\n'.join(rows)+'\n};\n');print('TOTAL',total,flush=True)
if __name__=='__main__':main()
