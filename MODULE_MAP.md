# Module map

## Capabilities

Install `tigr-checksums` with `daomai install tigr-checksums`. Public imports `crc32` and `adler32` resolve through `checksums/exports/`. The module has no runtime distribution dependencies. See the [README consumer examples](README.md#import).

| Capability | API | Implementation owner |
| --- | --- | --- |
| IEEE CRC-32 of a buffer or a series of blocks | `crc32`, `crc32_update` | `checksums/crc32.tg` |
| Combine CRC-32 values and reuse length operators | `crc32_combine`, `crc32_combine_gen`, `crc32_combine_op` | `checksums/crc32.tg` |
| Adler-32 one-shot, incremental, and combine | `adler32`, `adler32_update`, `adler32_combine` | `checksums/adler32.tg` |

Both aliases are verified on Windows x64 and glibc Linux x64. The generated signatures below predate the incremental and combine APIs.

- Distribution/import identifiers: `adler32, crc32`

## Source ownership

- `checksums/adler32.tg`
- `checksums/crc32.tg`
- `checksums/exports/adler32.tg`
- `checksums/exports/crc32.tg`

## Public API

- `checksums/adler32.tg` — `adler32(data: list[int])`
- `checksums/crc32.tg` — `crc32(data: list[int])`

## Dependencies

- `checksums/exports/adler32.tg` → `checksums.adler32`
- `checksums/exports/crc32.tg` → `checksums.crc32`
