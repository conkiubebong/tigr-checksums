"""Generate deterministic checksum vectors using a system zlib."""

from ctypes import CDLL, c_int64, c_ulong
from ctypes.util import find_library
from pathlib import Path
import sys
import zlib


def function(library, name, argtypes):
    symbol = getattr(library, name)
    symbol.argtypes = argtypes
    symbol.restype = c_ulong
    return symbol


def zero_crc(length, combine):
    remaining, block, width, result = length, zlib.crc32(b"\0"), 1, 0
    while remaining:
        if remaining & 1:
            result = combine(result, block, width)
        remaining >>= 1
        if remaining:
            block = combine(block, block, width)
            width <<= 1
    return result


def main(path):
    library = CDLL(find_library("z"))
    crc = function(library, "crc32_combine64", (c_ulong, c_ulong, c_int64))
    adler = function(library, "adler32_combine64", (c_ulong, c_ulong, c_int64))
    operator = function(library, "crc32_combine_gen64", (c_int64,))
    rows = []
    for length in [*range(33), 255, 5552, 8193, 65521, 65535]:
        data = bytes((31 * index + 17 * length) % 256 for index in range(length))
        split = length // 3
        left, right = data[:split], data[split:]
        cc, aa = zlib.crc32(data), zlib.adler32(data)
        cl, cr = zlib.crc32(left), zlib.crc32(right)
        al, ar = zlib.adler32(left), zlib.adler32(right)
        assert crc(cl, cr, len(right)) == cc
        assert adler(al, ar, len(right)) == aa
        rows.append(("buffer", length, cl, cr, cc, al, ar, aa, operator(len(right))))
    for length in [0, 1, 65521, 65522, 2**31, 2**32 + 1, 2**40 + 17, 2**63 - 1]:
        left = bytes([0, 1, 255, 127])
        cl, al = zlib.crc32(left), zlib.adler32(left)
        cr, ar = zero_crc(length, crc), ((length % 65521) << 16) | 1
        rows.append(("length", length, cl, cr, crc(cl, cr, length), al, ar, adler(al, ar, length), operator(length)))
    path.write_text("".join("|".join(map(str, row)) + "\n" for row in rows), encoding="ascii")
    print(f"{len(rows)} reference rows from zlib {zlib.ZLIB_RUNTIME_VERSION}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
