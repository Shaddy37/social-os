"""Unpack a music track that scripts/music_pull.py packed into a PNG.  python unpack_png.py in.png out.mp3"""
import struct, sys
import numpy as np
from PIL import Image
b = np.asarray(Image.open(sys.argv[1]).convert('RGB')).tobytes()
n = struct.unpack('>Q', b[:8])[0]
open(sys.argv[2], 'wb').write(b[8:8 + n]); print('unpacked', n, 'bytes ->', sys.argv[2])
