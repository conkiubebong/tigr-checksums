# zlib checksum comparison

The reference for the incremental and combine operations is the [zlib checksum API](https://zlib.net/manual.html#Checksum). The owned Python oracle calls zlib 1.3.1 through Python's zlib module and the system library's 64-bit combine functions.

| Capability | Evidence |
| --- | --- |
| One-shot and incremental IEEE CRC-32 and Adler-32 | 38 owned byte vectors including empty blocks, all byte values, and lengths around the Adler modulus. |
| Combine CRC-32 and Adler-32 values | 38 real buffers and eight synthetic zero-filled right-hand lengths through 2^63−1, without giant allocations. |
| Reusable CRC operators | The operator value and the result from applying it agree with zlib for all 46 vectors. |
| Scope | Windows x64 and glibc Linux x64 interpreter and native outputs. The Tigr APIs raise ValueError for negative right-hand lengths. No file I/O or compression is part of these checksum APIs. |
