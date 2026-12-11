# tigr-checksums

Calculate CRC-32 and Adler-32 checksums.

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

## Test

Run the release-profile test from this checkout.

```sh
daomai build tests/smoke_test.tg --path . --path checksums/exports --release -o module-test
./module-test
```

On Windows use `module-test.exe` for the output and executable. Verified native hosts: windows-x64, linux-x64.

## Metadata and license

[update.json](update.json) records the release ZIP, SHA-256, public imports and dependencies.

[LICENSE-APACHE](LICENSE-APACHE), [LICENSE-MIT](LICENSE-MIT)

## API reference

Pass an entire buffer as `list[int]`, with each byte in `0..255`. Both functions return their unsigned 32-bit result as a Tigr `int`.

| Import | API | Behavior |
| --- | --- | --- |
| `adler32` | `adler32(data)` | Compute Adler-32 with the initial accumulator value `1`. Empty input returns `1`. |
| `adler32` | `ADLER_MOD` | Modulus `65521` used for the two Adler accumulators. |
| `crc32` | `crc32(data)` | Compute reflected IEEE CRC-32, using the same variant as ZIP and PNG. Empty input returns `0`. |
| `crc32` | `CRC32_TABLE` | Lookup table used by the CRC implementation. Callers should treat it as read-only. |


## Module map

See [MODULE_MAP.md](MODULE_MAP.md) for source ownership, public API signatures and import/dependency edges.

