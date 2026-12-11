# tigr-checksums

Adler-32 and CRC-32 (IEEE, reflected) checksums for Tigr. Used for file integrity checks, ZIP, PNG and gzip. Both algorithms support one-shot, incremental update, and combine operations. Runs on Windows x64 and Linux x64.

## Install

```
daomai install tigr-checksums
```

## Quick start

```tigr
from adler32 import adler32, adler32_update
from crc32 import crc32, crc32_update

data: list[int] = [1, 2, 3, 4, 5]

a: int = adler32(data)                # Adler-32 of the full buffer
c: int = crc32(data)                  # CRC-32 of the full buffer

# Incremental use: feed chunks
c2: int = crc32_update(0, data[0:3])
c2 = crc32_update(c2, data[3:5])      # same result as crc32(data)
```

## API

### `adler32(data: list[int]) -> int`
Return the Adler-32 of a byte list. Empty input returns 1.

### `adler32_update(previous: int, data: list[int]) -> int`
Extend an Adler-32 checksum with additional bytes.

### `adler32_combine(left: int, right: int, right_length: int) -> int`
Combine two Adler-32 values computed over adjacent segments. `right_length` is the byte count of the right segment.

### `crc32(data: list[int]) -> int`
Return the IEEE CRC-32 of a byte list. Empty input returns 0.

### `crc32_update(previous: int, data: list[int]) -> int`
Extend a CRC-32 checksum with additional bytes.

### `crc32_combine(left: int, right: int, right_length: int) -> int`
Combine two CRC-32 values computed over adjacent segments.

### `crc32_combine_gen(right_length: int) -> int`
Pre-compute the reusable combination operator for a fixed right-segment length. Pass the returned operator to `crc32_combine_op` to avoid recomputing it for each call.

### `crc32_combine_op(left: int, right: int, operator: int) -> int`
Combine two CRC-32 values using a precomputed operator from `crc32_combine_gen`.

## Platform support

| Platform | Status |
|----------|--------|
| Windows x64 | ✅ |
| Linux x64 | ✅ |
| Android ARM64 | ❌ |

## License
MIT or Apache-2.0 — see LICENSE files.
