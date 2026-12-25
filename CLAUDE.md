# Hashes

Follow [Faun's style guide](https://github.com/faun-lang/faun/blob/main/docs/STYLE.md)
for the API, its documentation and its `expect` examples.

Before a commit:

```sh
faun test src/hashes.fn
faun docs src/hashes.fn -o site --deny-warnings
faun build -o digest examples/digest.fn && python3 tests/check.py ./digest  # needs the blake3 package
```
