# Sub-GHz payloads


## Build and replay

Use CMake 3.16 or later, a C++17 compiler and Python 3.11 or later. Run these commands at the repository root.

```sh
cmake -S . -B build/all
cmake --build build/all
(cd build/all && ctest --output-on-failure)
python3 -B tests/test_samples.py
```

Run `python3 -B tools/watch.py example.temperature` to rebuild and replay synthetic cases after each edit. Stop with Ctrl+C. Omit the ID to exercise every sample. To compile a single sample once, configure a separate build with `-DDEVICE_SAMPLE=example.temperature`.

## Temperature example

Include `SubgTemperature.h` and call `devices::subg::Temperature(sensor, payload)`. The result is an optional integer in hundredths of a degree Celsius. An empty result means no reading.

Use the synthetic five-byte payload 01 02 54 FF 83 with sensor 2. Byte 0 is version 1, byte 1 is the nonzero sensor ID and byte 2 is ASCII T. Bytes 3 and 4 encode -125 as a signed big-endian integer. Reject wrong versions, IDs, lengths and values outside -4000 through 12500. The caller verifies the source and frame integrity.

The `devices_subg` interface target provides the headers. The standalone build also produces `samples_subg` and the replay executable. See the [sample files](devices/example/temperature), [contribution guide](CONTRIBUTING.md), [AI instructions](AGENTS.md) and [release checks](docs/github.md).
