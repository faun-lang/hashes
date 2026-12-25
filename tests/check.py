"""Checks the digest example, built, against Python's hashlib and zlib and the
official BLAKE3 package, on inputs of many sizes.

    tests/check.py DIGEST
"""

import hashlib
import random
import subprocess
import sys
import zlib

import blake3

EXPECTED = {
    "blake3": lambda data: blake3.blake3(data).hexdigest(),
    "sha256": lambda data: hashlib.sha256(data).hexdigest(),
    "sha384": lambda data: hashlib.sha384(data).hexdigest(),
    "sha512": lambda data: hashlib.sha512(data).hexdigest(),
    "crc32": lambda data: str(zlib.crc32(data)),
    "adler32": lambda data: str(zlib.adler32(data)),
}

chance = random.Random(1)
edges = {
    abs(near + step)
    for near in [0, 64, 112, 128, 1024, 2048, 3072, 65536, 131072, 1 << 20]
    for step in [-9, -8, -1, 0, 1, 8]
}
inputs = [chance.randbytes(size) for size in sorted(edges)]
inputs += [chance.randbytes(chance.randrange(10_000)) for _ in range(100)]
# The largest sums Adler-32 can have, past several reductions.
inputs += [b"\xff" * 17_000_003]

for name, expected in EXPECTED.items():
    for data in inputs:
        done = subprocess.run([sys.argv[1], name], input=data, capture_output=True)
        printed = done.stdout.decode().strip()
        if done.returncode or printed != expected(data):
            sys.exit(f"{name} of {len(data)} bytes: {printed}, not {expected(data)}")
print(f"{len(inputs)} inputs agree for each of {', '.join(EXPECTED)}")
