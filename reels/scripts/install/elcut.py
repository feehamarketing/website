import json,subprocess,os,re,sys
name, wav, cuts = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
d=f'/home/claude/install/{name}/el'; os.makedirs(d+'/clips',exist_ok=True)
total=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav]))
dur={}
for k,(a,b) in cuts.items():
    a=max(0,a-0.04); b=min(total,b+0.08)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',wav,'-ss',str(a),'-to',str(b),'-af','afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse',f'{d}/clips/{k}.wav'],check=True)
    dur[k]=round(b-a,3)
json.dump(cuts,open(f'{d}/cuts.json','w'))
src=open('/home/claude/install/timeline.py').read()
mins=eval(re.search(r"'%s':(\[[^\]]*\])"%name[0],src).group(1))
t=0.35; L={}; D={}
for i,k in enumerate(sorted(dur)):
    L[k]=round(t,3); D[k]=dur[k]; t+=max(dur[k]+0.5,mins[i])
tl={"fps":30,"dur":round(t+0.6,2),"lines":L,"lineDur":D}
json.dump(tl,open(f'/home/claude/install/{name}/timeline.json','w'))
json.dump(tl,open(f'/home/claude/website/reels/src/install/{name}.json','w')); print(name, tl['dur'])
