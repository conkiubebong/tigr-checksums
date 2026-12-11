# Checksum composition

Use finalized unsigned checksums as incremental inputs. The CRC uses reflected IEEE polynomial arithmetic, and the reusable combine operator depends only on the length of the right-hand segment. Adler combination uses the same byte count modulo 65521. Compare the implementation against zlib for real buffers and logical lengths beyond the 32-bit range.
