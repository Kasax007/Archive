"""online.py NAME PACK LOOK: rehearsal of the installation with a player on the server (local test server, PRIVATE outputs).
Writes the client's plan (stands on the owner's little island while everything is placed, then the walk that act.py has made for NAME) and drives deploy.py --local beside it."""
import json, os, re, subprocess, sys, time
SP='/tmp/claude-0/s/227496826151/scratchpad/'; B=SP+'base/'
def plan(name):
    P=json.load(open(B+f'private.json')); ox,oz=P['ox'],P['oz']; f=B+f'out/{name}.plan.json'; Q=json.load(open(f))
    Q['tests']=[dict(mod='installation',steps=[{'c':'gamemode survival @p','t':5},{'tp':[ox-79.5,138.1,oz-44.5,-60,5],'t':20},{'w':200},{'drawn':1},{'shot':'before'},{'until':'REHEARSAL OVER','max':1500,'name':'the player stays connected while everything is placed','shots':'while'},
        {'c':'data get entity @p Health','expect':'20.0','name':'and is unharmed','t':10},{'w':100},{'drawn':1},{'shot':'after'},{'c':'gamemode creative @p','t':5}])]+Q['tests']
    json.dump(Q,open(f,'w'))
def drive(name,pack,look):
    D=['python3',B+'deploy.py','--local']; o=open(B+f'out/{name}.drive.txt','w')
    def step(*a):
        print('==',*a,file=o,flush=True); r=subprocess.run(D+list(a),stdout=o,stderr=subprocess.STDOUT,cwd=B); print('exit',r.returncode,file=o,flush=True); return r.returncode==0
    log=B+f'out/{name}-s.log'; t0=time.time()
    while not (os.path.exists(log) and os.path.getmtime(log)>t0-5 and 'joined the game' in open(log,errors='replace').read()):
        time.sleep(3)
        if time.time()-t0>900: print('nobody has joined',file=o,flush=True); return
    time.sleep(75); ok=step('who') and step('push',B+'out/scan_new') and step('data',B+'chk/t9') and step('clean') and step('push',pack) and step('who') and step('place',look) and step('clean')
    sys.path.insert(0,B); sys.argv=['x','--local']; import deploy; deploy.S=deploy.Local(); deploy.S.cmd('tellraw @a "REHEARSAL OVER '+('fine' if ok else 'with a fault')+'"'); print('over',ok,round(time.time()-t0),'s',file=o,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='plan': plan(sys.argv[2])
    else: drive(*sys.argv[1:4])
