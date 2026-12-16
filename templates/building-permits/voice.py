# usage: python3 voice.py [tempo]   reads vo/0.wav, vo/1.wav ... (one per scene, in order); writes voice.wav + durs.js (scene lengths)
import subprocess as S,sys,glob,json,os
T=sys.argv[1] if len(sys.argv)>1 else '1.0'
F=sorted(glob.glob('vo/*.wav'),key=lambda f:int(os.path.basename(f)[:-4]));D=[];P=[]
ff=['ffmpeg','-loglevel','error','-y'];z='silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse'
dur=lambda f:float(S.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
for i,f in enumerate(F):
    a=f'/tmp/vt{i}.wav';S.check_call(ff+['-i',f,'-af',f'{z},silenceremove=stop_periods=-1:stop_duration=0.32:stop_threshold=-42dB:stop_silence=0.28,atempo={T},aresample=48000,adelay=120','-ac','1',a])
    n=round((dur(a)+(1.0 if i==len(F)-1 else .35))*30)/30;b=f'/tmp/vp{i}.wav';S.check_call(ff+['-i',a,'-af','apad','-t',str(n),b]);D.append(round(n,4));P.append(b)
open('/tmp/vl.txt','w').write(''.join(f"file '{p}'\n" for p in P))
S.check_call(ff+['-f','concat','-safe','0','-i','/tmp/vl.txt','-af','loudnorm=I=-15:TP=-1.5,aresample=48000','voice.wav'])
open('durs.js','w').write('window.DURS='+json.dumps(D)+';');print(D,'total',round(sum(D),2))
