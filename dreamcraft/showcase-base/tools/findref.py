"""findref.py MODDIR WORD1 [WORD2 ...] : classes (nested jars included) whose constant pool holds all the words"""
import sys, zipfile, io, os
W=[w.encode() for w in sys.argv[2:]]
def scan(z,label,deep=0):
    for n in z.namelist():
        if n.endswith('.class'):
            b=z.read(n)
            if all(w in b for w in W): print(label,'|',n)
        elif n.endswith('.jar') and deep<3:
            try: scan(zipfile.ZipFile(io.BytesIO(z.read(n))),label+'>'+os.path.basename(n),deep+1)
            except Exception as e: pass
for j in sorted(os.listdir(sys.argv[1])):
    if j.endswith('.jar'):
        try: scan(zipfile.ZipFile(os.path.join(sys.argv[1],j)),j)
        except Exception as e: print('?',j,e)
