# queue_pause.py freeze | thaw | list: holds the runs that wait for the build lock (they keep their place) and lets them go on in their old order
import os,signal,sys,time
mode=sys.argv[1]
procs={}
for p in filter(str.isdigit,os.listdir('/proc')):
    try:
        st=open('/proc/%s/stat'%p).read(); name=st[st.index('(')+1:st.rindex(')')]; f=st[st.rindex(')')+2:].split()
        procs[int(p)]=(name,f[0],int(f[1]),int(f[19]))
    except OSError: pass
parents={v[2] for v in procs.values()}
waiting=sorted((v[3],p) for p,v in procs.items() if v[0]=='flock' and p not in parents)
running=[p for p,v in procs.items() if v[0]=='flock' and p in parents]
for start,p in waiting:
    if mode=='freeze': os.kill(p,signal.SIGSTOP)
    if mode=='thaw': os.kill(p,signal.SIGCONT); time.sleep(0.3)
    cmd=open('/proc/%d/cmdline'%p).read().replace('\0',' ')
    print(p,os.path.basename(os.readlink('/proc/%d/cwd'%p)),procs[p][1],cmd[-150:].strip().replace('\n',' '))
print(mode,len(waiting),'waiting; running:',running)
