# Роликтің әуені мен дыбыстары толығымен кодпен синтезделген (авторлық құқық мәселесі жоқ).
import numpy as np, wave, sys, os
R=44100; D=78; N=R*D; rng=np.random.default_rng(3); M=np.zeros((N,2)); F=np.zeros((N,2))
f=lambda m:440*2**((m-69)/12)
def put(b,t,s,g=1,pan=0):
    i=int(t*R); s=s[:max(0,N-i)]; b[i:i+len(s),0]+=s*g*(1-pan)**.5; b[i:i+len(s),1]+=s*g*(1+pan)**.5
def piano(m,d=3):
    t=np.arange(int(d*R))/R; s=sum(np.sin(2*np.pi*f(m)*k*t*(1+.0004*k*k))*a*np.exp(-t*(1.3+.7*k)) for k,a in [(1,1),(2,.35),(3,.14),(4,.06)])
    return s*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.2)
def pluck(m,d=1.2):
    t=np.arange(int(d*R))/R; return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t)*np.exp(-t*8))*np.exp(-t*5)*np.minimum(1,t/.003)
def pad(ms,d):
    t=np.arange(int(d*R))/R; e=np.minimum(1,t/1.0)*np.minimum(1,(d-t)/1.0); return sum(np.sin(2*np.pi*f(m)*t+k)+np.sin(2*np.pi*f(m)*1.003*t)for k,m in enumerate(ms))*e
Am,Fm,C,G,Dm,Em=[57,60,64],[53,57,60],[55,60,64],[55,59,62],[57,62,65],[55,59,64]
# 0-20 с: баяу, жалғыздық; 20 с-тан: 100 BPM, жарық
for i,c in enumerate([Am,Fm,Am,Em]):
    t=i*5; put(M,t,pad(c,5.6),.022)
    for j,n in enumerate([c[0]+12,c[2]+12,c[1]+12,c[2]+12]): put(M,t+.3+j*1.15,piano(n),.13,(-.3,.2,-.1,.3)[j])
    put(M,t,piano(c[0]-12,5),.16)
B=.6; t=20.4; k=0; prog=[C,G,Am,Fm]; roots={id(C):48,id(G):43,id(Am):45,id(Fm):41}
while t<73.8:
    c=prog[k%4]; full=t>43; soft=t<29
    put(M,t,pad(c,B*4+.8),.018 if soft else .024); put(M,t,piano(roots[id(c)],3),.2); 
    if not soft: put(M,t+2*B,piano(roots[id(c)],2),.13)
    for j,n in enumerate([c[0],c[1],c[2],c[1]+12,c[2],c[0]+12,c[1]+12,c[2]]): put(M,t+j*B/2,pluck(n+12),.075 if soft else .1,(-1)**j*.35)
    if full:
        for j,n in enumerate([c[2]+12,c[1]+12]): put(M,t+j*2*B,piano(n+(0 if k%2 else 0),2.2),.13,.1)
    if t>29:
        for j in range(4):
            n=rng.normal(size=int(.05*R))*np.exp(-np.arange(int(.05*R))/R*90); put(M,t+j*B+B/2,np.diff(n,prepend=0),.035,.2)
            if full and j%2==0:
                q=np.arange(int(.25*R))/R; put(M,t+j*B,np.sin(2*np.pi*(48*q+8*(1-np.exp(-q*30))))*np.exp(-q*14),.3)
    t+=B*4;k+=1
for n in [48,55,60,64,67,72]: put(M,74.4+(n-48)*.006,piano(n,3.6),.17)
def noise(d,a,b):
    n=int(d*R); x=np.fft.rfft(rng.normal(size=n)); q=np.fft.rfftfreq(n,1/R); x[(q<a)|(q>b)]=0; y=np.fft.irfft(x,n); return y/np.abs(y).max()
def bell(m,d=1.1): t=np.arange(int(d*R))/R; return (np.sin(2*np.pi*f(m)*t)+.3*np.sin(2*np.pi*f(m)*2.76*t)*np.exp(-t*9))*np.exp(-t*5)
for c in [10,20,29,43,51,56.5,64,71]:
    s=noise(.75,250,2600); put(F,c,s*np.sin(np.linspace(0,np.pi,len(s)))**2,.13)
for i in range(26): put(F,30+i*.115+rng.uniform(0,.03),noise(.022,1800,6000)*np.hanning(int(.022*R)),.12,-.3)
for a,m in [(34.6,79),(35.1,84),(36.7,72),(37.05,76),(37.4,79),(23.5,72),(23.6,79),(74.05,79),(64.8,67),(65.35,72),(65.9,79)]: put(F,a,bell(m,.7),.07)
for a,m in [(39.6,79),(39.72,84),(43.8,84),(43.95,88),(47.2,79),(47.32,86)]: put(F,a,bell(m),.12)
put(F,47.02,noise(.03,600,3000)*np.hanning(int(.03*R)),.3)
for i in range(12):
    s=noise(.17,700,4200); put(F,51.3+i*.449,s*np.exp(-np.linspace(0,5,len(s))),.13,-.5+i*.09)
w=noise(10,80,420); put(F,0,w*np.minimum(1,np.linspace(0,8,len(w)))*np.linspace(1,.5,len(w)),.05)
# жеңіл реверб
def rev(b):
    o=b.copy()
    for d,g in [(.031,.25),(.047,.2),(.083,.16),(.127,.12),(.191,.08)]: k=int(d*R); o[k:]+=b[:-k][:,::-1]*g
    return o
M=rev(M); e=np.ones(N); e[-int(1.6*R):]=np.linspace(1,0,int(1.6*R))**1.5
V=np.zeros(N)
def load(p):
    with wave.open(p) as h: x=np.frombuffer(h.readframes(h.getnframes()),np.int16)/32768; return np.interp(np.arange(0,len(x),h.getframerate()/R),np.arange(len(x)),x)
import json
if len(sys.argv)>2:
    for a,p in json.load(open(sys.argv[2])): x=load(p); i=int(a*R); x=x[:N-i]; V[i:i+len(x)]+=x
duck=1-.62*np.minimum(1,np.convolve(np.abs(V)[::441]>.01,np.ones(50)/50,'same').repeat(441)[:N]*1.6)
X=(M/np.abs(M).max()*(.55 if not V.any() else .5)*duck[:,None]+F*1.0+V[:,None]*.95)*e[:,None]
X=np.tanh(X*1.1)/np.tanh(1.1)
with wave.open(sys.argv[1],'wb') as h: h.setnchannels(2);h.setsampwidth(2);h.setframerate(R);h.writeframes((X*32000).astype(np.int16).tobytes())
