# Module map

## Capabilities

Install `tigr-checksums` with `daomai install tigr-checksums`. Public imports `crc32` and `adler32` resolve through the root files `adler32.tg` and `crc32.tg`. The module has no runtime distribution dependencies. See the [README consumer examples](README.md#import).

| Capability | API | Implementation owner |
| --- | --- | --- |
| IEEE CRC-32 of a buffer or a series of blocks | `crc32`, `crc32_update` | `checksums/crc32.tg` |
| Combine CRC-32 values and reuse length operators | `crc32_combine`, `crc32_combine_gen`, `crc32_combine_op` | `checksums/crc32.tg` |
| Adler-32 one-shot, incremental, and combine | `adler32`, `adler32_bytes`, `adler32_update`, `adler32_combine` | `checksums/adler32.tg` |

Both imports are verified on Windows x64 and Linux x64.

- Distribution/import identifiers: `adler32, crc32`

## Source ownership

- `checksums/adler32.tg`
- `checksums/crc32.tg`
- `adler32.tg`
- `crc32.tg`

## Public API

- `adler32`: `adler32(data)`, `adler32_bytes(data)`, `adler32_update(previous, data)`, `adler32_combine(left, right, right_length)`, `ADLER_MOD`, `ADLER_BLOCK`.
- `crc32`: `crc32(data)`, `crc32_update(previous, data)`, `crc32_combine(left, right, right_length)`, `crc32_combine_gen(right_length)`, `crc32_combine_op(left, right, operator)`, `CRC32_TABLE`.

## Dependencies

- `adler32.tg` → `checksums.adler32`
- `crc32.tg` → `checksums.crc32`
