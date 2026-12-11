# tigr-checksums

Calculate CRC-32 and Adler-32 checksums.

## Capabilities

- Compute IEEE CRC-32 for ZIP, PNG, or gzip-style data and Adler-32 for zlib-style data.
- Extend a checksum with another byte block using `crc32_update` or `adler32_update`.
- Combine independently computed checksums in order with the byte length of the right-hand block. Cache a CRC-32 operator when combining blocks of the same right-hand length.

Distribution `tigr-checksums` exposes `crc32` and `adler32`. It has no runtime module dependencies. The interpreter and native builds are tested on Windows x64 and glibc Linux x64. Update and combine APIs are available in this checkout as a source preview.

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

The source tree keeps public entry files in `checksums/exports/`. The release ZIP exposes the names listed above directly.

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

## Test

Run the release-profile test from this checkout.

```sh
daomai build tests/smoke_test.tg --path . --path checksums/exports --release -o module-test
./module-test
```

On Windows use `module-test.exe` for the output and executable.

Generate differential fixture data using Python 3 and a system zlib with the 64-bit combine APIs. Then run the same file on both hosts.

```sh
python3 tests/zlib_reference.py REFERENCE.txt
daomai run --strict --path . --path checksums/exports tests/chunks.tg -- REFERENCE.txt
daomai build tests/chunks.tg --path . --path checksums/exports --release -o chunks-test
./chunks-test REFERENCE.txt
```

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

