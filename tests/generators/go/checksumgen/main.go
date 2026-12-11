// Generates tests/vectors/checksums.txt with Go's standard library
// (hash/crc32 IEEE and hash/adler32).
// Run from tests/generators/go: go run ./checksumgen > ../../vectors/checksums.txt
// Line format: kind<TAB>length<TAB>crc32<TAB>adler32
// kind "seq": byte i = (31*i + 17*length) mod 256; kind "ff": every byte 0xff.
package main

import (
	"fmt"
	"hash/adler32"
	"hash/crc32"
)

func main() {
	lengths := []int{}
	for i := 0; i <= 300; i++ {
		lengths = append(lengths, i)
	}
	lengths = append(lengths, 1023, 1024, 1025, 5551, 5552, 5553, 65535, 65536, 65537, 1048575, 1048576, 1048577, 2097152, 3000000)
	for _, n := range lengths {
		d := make([]byte, n)
		for i := range d {
			d[i] = byte((31*i + 17*n) % 256)
		}
		fmt.Printf("seq\t%d\t%d\t%d\n", n, crc32.ChecksumIEEE(d), adler32.Checksum(d))
	}
	for _, n := range []int{1, 255, 5552, 5553, 1048576, 1048577, 3000000, 5000000} {
		d := make([]byte, n)
		for i := range d {
			d[i] = 0xff
		}
		fmt.Printf("ff\t%d\t%d\t%d\n", n, crc32.ChecksumIEEE(d), adler32.Checksum(d))
	}
}
