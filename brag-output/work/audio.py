import numpy as np, wave
SR=44100; DUR=22.0; N=int(SR*DUR); BEAT=0.5
rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def hz(m): return 440*2**((m-69)/12)
def add(sig,t0,gain=1.0,pan=0.0):
    i=int(round(t0*SR)); j=min(N,i+len(sig))
    if j<=i: return
    s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt((1-pan)/2)*1.414/1.414*np.cos((pan+1)*np.pi/4)*1.414
    R[i:j]+=s*np.sin((pan+1)*np.pi/4)*1.414
def env(n,a=0.005,d=0.3):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.empty_like(x); acc=0.0
    # vectorized one-pole via lfilter-like recursion in chunks is slow; use FFT filter instead
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X/= (1+1j*f/fc); return np.fft.irfft(X,len(x))
def hp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*= (1j*f/fc)/(1+1j*f/fc); return np.fft.irfft(X,len(x))

# Am F C G  (bars of 2s)
prog=[[57,60,64],[53,57,60],[48,55,60,64],[55,59,62]]
bars=11
# --- pad ---
pad=np.zeros(N)
for b in range(bars):
    ch=prog[b%4] if b<10 else prog[0]
    t0=b*2.0; n=int(SR*(2.0 if b<10 else 2.0)); t=np.arange(n)/SR
    e=np.minimum(1,t/0.08)*np.minimum(1,(2.0-t)/0.08) if b<10 else np.minimum(1,t/0.08)*np.exp(-t/0.9)
    s=np.zeros(n)
    for m in ch:
        for det in (-0.08,0.08):
            ph=2*np.pi*hz(m+det)*t
            s+=sum(np.sin(k*ph)/k for k in range(1,6))
    i=int(t0*SR); pad[i:i+n]+=s*e
pad=lp(pad,1400)*0.035
# --- pluck arp (8ths) ---
arp=np.zeros(N)
for k in range(int(DUR/0.25)):
    t0=k*0.25; b=int(t0//2);
    if b>=10:
        if t0>=20.0: continue
    ch=prog[b%4]; notes=[ch[0]+12,ch[1]+12,ch[2]+12,ch[0]+24]
    m=notes[[0,1,2,3,2,1,2,3][k%8]]
    n=int(0.45*SR); t=np.arange(n)/SR
    bright=0.35+0.65*min(1,t0/6.0)
    s=(np.sin(2*np.pi*hz(m)*t)+bright*0.5*np.sin(4*np.pi*hz(m)*t)+bright*0.25*np.sin(6*np.pi*hz(m)*t))*env(n,0.003,0.12)
    i=int(t0*SR); j=min(N,i+n); arp[i:j]+=s[:j-i]*(0.75 if k%2 else 1.0)
arp*=0.06
# --- bass (from 6s, 8ths) ---
bass=np.zeros(N)
for k in range(int(6/0.25),int(20/0.25)):
    t0=k*0.25; b=int(t0//2); m=prog[b%4][0]-12
    if b%4==2: m=48-12
    n=int(0.24*SR); t=np.arange(n)/SR
    s=np.tanh(1.8*np.sin(2*np.pi*hz(m)*t))*np.minimum(1,t/0.004)*np.minimum(1,(0.24-t)/0.02)*(0.7+0.3*np.exp(-t/0.05))
    i=int(t0*SR); bass[i:i+n]+=s*(1.0 if k%2==0 else 0.8)
bass=lp(bass,500)*0.16
bass=np.concatenate([bass[:20*SR], bass[20*SR:]])
# --- drums ---
drums=np.zeros(N)
def kick():
    n=int(0.35*SR); t=np.arange(n)/SR
    f=45+85*np.exp(-t/0.035); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t/0.14)*np.minimum(1,t/0.002)
def hat():
    n=int(0.06*SR); return rng.standard_normal(n)*env(n,0.001,0.018)
def clap():
    n=int(0.25*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)
    e=np.exp(-t/0.07)*(1+0.6*np.exp(-((t-0.012)/0.003)**2)+0.5*np.exp(-((t-0.024)/0.003)**2))
    return x*e
K=kick()
hatbus=np.zeros(N); clapbus=np.zeros(N)
for k in range(int(DUR/BEAT)):
    t0=k*BEAT
    if 3.0<=t0<20.0:
        i=int(t0*SR); drums[i:i+len(K)]+=K*(0.55 if t0<6 else 0.85)
    if 6.0<=t0<20.0:
        if k%2==1:
            c=clap(); i=int(t0*SR); clapbus[i:i+len(c)]+=c
        h=hat(); i=int((t0+0.25)*SR); hatbus[i:i+len(h)]+=h
        h2=hat(); i=int(t0*SR); hatbus[i:i+len(h2)]+=h2*0.4
# final hit at 20
i=int(20*SR); drums[i:i+len(K)]+=K*0.9
drums=drums*0.42+ hp(hatbus,7000)*0.05 + lp(hp(clapbus,900),5000)*0.07
# --- sfx ---
sfx=np.zeros(N)
def whoosh(dur,peak_at):
    n=int(dur*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)
    e=np.where(t<peak_at,(t/peak_at)**2,np.exp(-(t-peak_at)/0.12))
    return lp(hp(x*e,400),3000)
for c,g in ((3,0.06),(6,0.07),(18,0.07)):
    w=whoosh(0.7,0.5); i=int((c-0.5)*SR); sfx[i:i+len(w)]+=w*g
for c,g in ((9.8,0.04),(14.8,0.04)):
    w=whoosh(0.8,0.4); i=int(c*SR); sfx[i:i+len(w)]+=w*g
# key taps, pitched in key (A5 C6 E6), on 8ths
for t0,m in ((11.0,81),(11.25,84),(11.5,88)):
    n=int(0.12*SR); t=np.arange(n)/SR
    s=np.sin(2*np.pi*hz(m)*t)*env(n,0.001,0.03)+0.3*rng.standard_normal(n)*env(n,0.0005,0.004)
    i=int(t0*SR); sfx[i:i+n]+=s*0.07
# chime on the flip (A6 + E7 bell)
n=int(1.2*SR); t=np.arange(n)/SR
bell=(np.sin(2*np.pi*hz(93)*t)+0.5*np.sin(2*np.pi*hz(100)*t)+0.2*np.sin(2*np.pi*hz(93)*2.76*t)*np.exp(-t/0.1))*env(n,0.002,0.4)
i=int(11.5*SR); sfx[i:i+n]+=bell*0.05
# soft shimmer at outro
i=int(18.0*SR); n=int(2*SR); t=np.arange(n)/SR
sh=sum(np.sin(2*np.pi*hz(m)*t) for m in (81,84,88,93))*env(n,0.01,0.6)
sfx[i:i+n]+=sh*0.012

# reverb (FFT convolution with decaying noise IR)
def reverb(x,decay=1.1,wet=0.25):
    n=int(decay*1.6*SR); t=np.arange(n)/SR
    irL=rng.standard_normal(n)*np.exp(-t/(decay/3)); irR=rng.standard_normal(n)*np.exp(-t/(decay/3))
    irL=lp(irL,5000); irR=lp(irR,5000); irL/=np.sqrt((irL**2).sum()); irR/=np.sqrt((irR**2).sum())
    M=1<<int(np.ceil(np.log2(len(x)+n)))
    X=np.fft.rfft(x,M)
    yl=np.fft.irfft(X*np.fft.rfft(irL,M),M)[:len(x)]; yr=np.fft.irfft(X*np.fft.rfft(irR,M),M)[:len(x)]
    return yl*wet, yr*wet
music_send=pad+arp+sfx*1.2+clapbus*0
rl,rr=reverb(pad*0.6+arp+sfx+lp(hp(clapbus,900),5000)*0.03)
# stereo: arp slightly wide via small delay
d=int(0.011*SR)
arpR=np.concatenate([np.zeros(d),arp[:-d]])
L=pad+arp+bass+drums+sfx+rl
R=pad+arpR+bass+drums+sfx+rr
# sidechain-ish duck on kick for pad/arp
# fade out end
fade=np.ones(N); fn=int(0.6*SR); fade[-fn:]=np.linspace(1,0,fn)
L*=fade; R*=fade
mix=np.stack([L,R],1)
mix=np.tanh(mix*1.4)/1.4
mix*=0.89/np.abs(mix).max()
pcm=(mix*32767).astype(np.int16)
with wave.open('music.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', N/SR)
