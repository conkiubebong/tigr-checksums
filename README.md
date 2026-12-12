# tigr-checksums

Calculate CRC-32 and Adler-32 checksums.

## Capabilities

- Compute IEEE CRC-32 for ZIP, PNG, or gzip-style data and Adler-32 for zlib-style data.
- Compute Adler-32 directly on a packed bytearray with `adler32_bytes` in the source checkout.
- Extend a checksum with another byte block using `crc32_update` or `adler32_update`.
- Combine independently computed checksums in order with the byte length of the right-hand block. Cache a CRC-32 operator when combining blocks of the same right-hand length.

Distribution `tigr-checksums` exposes `crc32` and `adler32`. It has no runtime module dependencies. The interpreter and native builds are tested on Windows x64 and Linux x64 (native, WSL Debian). The incremental and combine APIs ship in v0.2.0.

## Install

Run from the consumer project's directory.

```sh
daomai install tigr-checksums
```

You can also pass the ZIP URL from the [latest release](https://github.com/conkiubebong/tigr-checksums/releases/latest) to `daomai install`.

## Import

Save as `app.tg` and run `daomai run app.tg` after installation.

```tigr
from adler32 import adler32
from crc32 import crc32

data: list[int] = [49, 50, 51, 52, 53, 54, 55, 56, 57]
assert adler32(data) == 0x091E01DE
assert crc32(data) == 0xCBF43926
print("checksums match")
```

The distribution exposes the `adler32` and `crc32` imports and has no runtime module dependencies.

The public entry files `adler32.tg` and `crc32.tg` sit at the repository root and re-export `checksums/adler32.tg` and `checksums/crc32.tg`; v0.1.x kept them in `checksums/exports/`.

## Checksums from blocks

Use `0` as the initial CRC-32 and `1` as the initial Adler-32. Each update accepts the previous finalized value. Pass the actual byte length of the second part to combine independently calculated checksums.

```tigr
from crc32 import crc32, crc32_update, crc32_combine, crc32_combine_gen, crc32_combine_op
from adler32 import adler32, adler32_update, adler32_combine

left: list[int] = [49, 50, 51]
right: list[int] = [52, 53, 54, 55, 56, 57]
assert crc32_update(crc32_update(0, left), right) == 0xCBF43926
assert crc32_combine(crc32(left), crc32(right), len(right)) == 0xCBF43926
assert crc32_combine_op(crc32(left), crc32(right), crc32_combine_gen(len(right))) == 0xCBF43926
assert adler32_update(adler32_update(1, left), right) == 0x091E01DE
assert adler32_combine(adler32(left), adler32(right), len(right)) == 0x091E01DE
```

## Performance

Native release build (DaoMai 0.2.4, Windows x64), 1 MiB buffers, `benchmarks/bench_checksums.tg`:

| Function | MB/s |
| --- | --- |
| `adler32` before (a modulo per byte) | 90 |
| `adler32` now (modulo once per 1 MiB block) | about 1240 |
| `crc32` (one table lookup per byte) | about 315 |

`adler32_update` adds bytes into two 64-bit sums and reduces them modulo 65521 once per `ADLER_BLOCK` (1 MiB) instead of once per byte. The sums cannot overflow in that span (about 2**48 at most), so the result is the same as the per-byte version; zlib needs a 5552-byte block only because it uses 32-bit sums.

## Test

From a clean checkout, with `daomai` on the path:

```sh
powershell -NoProfile -ExecutionPolicy Bypass -File tests/run_tests.ps1
```

- `tests/test_checksums.tg`: 698 checks. Published check values (`123456789`, the fox sentence, `Wikipedia`), 323 differential vectors made by Go `hash/crc32` and `hash/adler32` (lengths 0 to 300, the block edges 1023/1024/1025, 5551/5552/5553, 65535/65536/65537, 1048575/1048576/1048577, up to 5 000 000 bytes of `0xff` to stress the deferred modulo; generator `tests/generators/go/checksumgen`), incremental updates at awkward split points, byte-by-byte updates, `crc32_combine` and `adler32_combine`, and the cached CRC operator.
- `tests/smoke_test.tg` and `tests/chunks.tg` are the older checks; `chunks.tg` compares against a corpus written by `tests/zlib_reference.py` (needs Python 3 with zlib).
- Run natively on Windows x64 and on Linux x64 (`--target linux-x64`, WSL Debian).

## Breaking changes and migration (v0.2.0)

None. Every name keeps its behavior; `ADLER_BLOCK` is new. The two entry files moved from `checksums/exports/` to the repository root, which does not change the import names `crc32` and `adler32`.
## Metadata and license

[update.json](update.json) records the release ZIP, SHA-256, public imports and dependencies.

[LICENSE-APACHE](LICENSE-APACHE), [LICENSE-MIT](LICENSE-MIT)

## API reference

Pass a buffer or block as `list[int]`, with each byte in `0..255`. Checksums are unsigned 32-bit values represented as Tigr `int`. Combine operations accept a nonnegative Tigr `int` for the right-hand byte count. A negative length raises `ValueError`.

| Import | API | Behavior |
| --- | --- | --- |
| `adler32` | `adler32(data)` | Compute Adler-32 with the initial accumulator value `1`. Empty input returns `1`. |
| `adler32` | `adler32_update(previous, data)` | Extend a finalized Adler-32 with a block of bytes. |
| `adler32` | `adler32_combine(left, right, right_length)` | Combine two checksums in concatenation order. |
| `adler32` | `ADLER_MOD` | Modulus `65521` used for the two Adler accumulators. |
| `crc32` | `crc32(data)` | Compute reflected IEEE CRC-32, using the same variant as ZIP and PNG. Empty input returns `0`. |
| `crc32` | `crc32_update(previous, data)` | Extend a finalized CRC-32 with a block of bytes. |
| `crc32` | `crc32_combine(left, right, right_length)` | Combine two CRC-32 values in concatenation order. |
| `crc32` | `crc32_combine_gen(right_length)` | Generate a reusable operator for a right-hand byte count. |
| `crc32` | `crc32_combine_op(left, right, operator)` | Combine two values using the reusable operator. |
| `crc32` | `CRC32_TABLE` | Lookup table used by the CRC implementation. Callers should treat it as read-only. |


## Module map

See [MODULE_MAP.md](MODULE_MAP.md) for source ownership, public API signatures and import/dependency edges.

