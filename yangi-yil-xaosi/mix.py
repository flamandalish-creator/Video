import numpy as np,subprocess,wave
SR=44100
D=[5.46,7.37,5.75,7.50,6.30,8.36,6.45,5.67]
st=[];a=0
for i,d in enumerate(D): st.append(a); a+=.15+d+.7+(1.2 if i==7 else 0)
N=int(a*SR); v=np.zeros(N); m=np.zeros(N); r=np.random.default_rng(1)
def add(buf,t,x):
    i=int(t*SR); x=x[:N-i]; buf[i:i+len(x)]+=x
for i,s in enumerate(st):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f's{i+1}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32).astype(float); add(v,s+.15,x/max(abs(x).max(),1e-6)*.85)
    T=np.arange(int(.4*SR))/SR
    add(m,s,.5*np.sin(2*np.pi*(120*T-90*T*T))*np.exp(-T*9))
    add(m,s,.12*r.standard_normal(len(T))*np.sin(np.pi*T/.4)**3)
def tone(f,d,dec): T=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*T)*np.exp(-T*dec)
beat=60/128; mel=[523,659,784,659,587,740,880,740]
for k in range(int(a/beat)):
    t=k*beat
    add(m,t,.35*tone(70,.2,20))
    add(m,t+beat/2,.05*r.standard_normal(int(.05*SR))*np.linspace(1,0,int(.05*SR)))
    add(m,t,.12*tone(mel[(k//2)%8],.3,10))
out=np.clip(v+m*.3,-1,1)
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32000).astype(np.int16).tobytes())
