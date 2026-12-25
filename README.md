# hashes

Digests and checksums for [Faun](https://github.com/faun-lang/faun):
BLAKE3, SHA-256, SHA-384, SHA-512, CRC-32 and Adler-32. Each takes a whole
message at once or a piece at a time.

The [documentation](https://faun-lang.github.io/hashes/) lists the API, with
examples. [`examples/digest.fn`](examples/digest.fn) hashes standard input of
any size, and [`examples/verify.fn`](examples/verify.fn) checks a download
against a published digest.

## Which to use

- **BLAKE3** for digests of your own. It is the fastest of the four digests
  here, and can also use a key, derive keys and return digests of any size.
- **SHA-256, SHA-384 or SHA-512** where a format, a standard or another
  program requires it.
- **CRC-32** to catch accidents, or where a format has it, as gzip, zip and
  PNG do. Anyone can change a message and keep its checksum.
- **Adler-32** only where a format has it, as zlib does. It is weaker than
  CRC-32 on short messages.

None of these is right for storing passwords. They are fast, so guesses are
cheap. Use a password hash such as Argon2.

## Decisions

A hash in progress is an ordinary value. Adding bytes returns a new one, and you
can read the digest at any point and carry on. If several messages start the
same way, you can hash the shared start once.

Each digest has its algorithm in its type. You can't compare a `Digest(Sha256)`
with a `Digest(Blake3)`, and `Digest.from_hex` rejects text of the wrong length
for the algorithm.

A checksum is a `U32`, because the formats that have one store and compare it as
a number.

Don't compare digests with `==` to check a secret. It may take longer when more
bytes agree, which can help an attacker guess the digest of a message under a
key. Faun doesn't guarantee how long any code takes, so the library can't offer
a safe comparison.

MD5 and SHA-1 are broken, so they aren't included. Use
[md5](https://github.com/faun-lang/md5) for a format that needs MD5. SHA-224 and
SHA-512/256 aren't included either, because few formats use them.

The names follow Rust's [blake3](https://docs.rs/blake3) and
[sha2](https://docs.rs/sha2), without `finalize`, since you can keep adding
bytes after you read a digest. A digest type for each algorithm, with `from_hex`
and `to_hex`, follows [Roc's](https://roc-lang.org/builtins/main/Crypto/).

## Beside Rust's crates

The time this library takes as a multiple of the time the
[sha2](https://docs.rs/sha2), [blake3](https://docs.rs/blake3),
[crc32fast](https://docs.rs/crc32fast) and [adler2](https://docs.rs/adler2)
crates take, so below 1 is faster. The
[benchmarks](https://github.com/faun-lang/benchmarks) repository has the
programs, in `libraries/hashes`. Rust is built with link-time optimization.

| Case                       | Faun / Rust |
| -------------------------- | ----------- |
| SHA-512 of 1 MiB           | 2.7x        |
| BLAKE3 of 64-byte records  | 2.9x        |
| Adler-32 of 1 MiB          | 3.2x        |
| SHA-256 of 64-byte records | 7.6x        |
| SHA-256 of 1 MiB           | 8.3x        |
| BLAKE3 of 1 MiB            | 12x         |
| CRC-32 of 1 MiB            | 44x         |

The processor measured has SHA instructions, which the sha2 crate uses. On one
without them, SHA-256 takes about twice as long as Rust's. The crates for
BLAKE3 and the checksums use vector instructions.

## How to add to your project

Each [release](https://github.com/faun-lang/hashes/releases)'s notes give
the line to add to your package's `uses`.

## Releasing

Push a version tag. The release workflow tests the library, bundles it,
publishes the bundle on the tag's release, and publishes the documentation
to GitHub Pages. A breaking change raises the minor version, and anything
else the patch version.

## License

[Zero-Clause BSD](LICENSE), as Faun is.
