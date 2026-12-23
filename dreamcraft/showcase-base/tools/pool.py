"""pool.py WORLD [TEXT]: how much energy is in the shared store of the base (the server must have saved: save-all flush)?  Prints amounts only, never the owner."""
import sys, gzip, struct, re, time
f='/tmp/claude-0/s/227496826151/scratchpad/srv/%s/dimensions/minecraft/overworld/data/techreborn/idsu.dat'%sys.argv[1]
try: b=open(f,'rb').read()
except OSError: print('POOL no file yet'); sys.exit()
try: b=gzip.decompress(b)
except Exception: pass
print('POOL',' '.join(sys.argv[2:]),[f"{struct.unpack('>q',b[m.end():m.end()+8])[0]:,}" for m in re.finditer(rb'\x04\x00\x06energy',b)],time.strftime('%H:%M:%S'),flush=True)
