# guard.py <t0 HH:MM:SS> <u0> <end HH:MM:SS> [units per window]: sets the brake at 0.70 of the window (no new legs start), ends (and wakes the lead) at 0.90,
# or at the end of the window, where it takes the brake off again
import sys,time,os
sys.argv_=sys.argv[:]; a=sys.argv[1:]; sys.argv=['x','calib','00:00:00','00:00:01']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import watch
t0,u0,end=watch.ts(a[0]),float(a[1]),watch.ts(a[2]); W=float(a[3]) if len(a)>3 else 37.0; B='/home/user/ref/brake'
while True:
    now=time.time(); t,by=watch.units(t0,now); e=u0+t/1e6/W
    print(time.strftime('%H:%M:%S',time.gmtime(now)),'%.3f'%e,flush=True)
    if now>=end:
        if os.path.exists(B): os.remove(B)
        print('the window is new, brake off'); break
    if e>=0.70 and not os.path.exists(B): open(B,'w').write('window at %.2f\n'%e); print('brake on',flush=True)
    if e>=0.90: print('0.90 reached: the lead decides'); break
    time.sleep(min(60,max(1,end-now)))
