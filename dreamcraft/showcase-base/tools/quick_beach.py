"""builds only the beach isle on the untouched terrain (for a look)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base/design')
import numpy as np, kit
import d_beach; d_beach.build(True)
from kit import connect
connect((-240,40,-240,-90,130,-90)); print(kit.UNKNOWN); np.savez_compressed('/dev/shm/beach.npz',v=kit.V,s=np.array(kit.S))
