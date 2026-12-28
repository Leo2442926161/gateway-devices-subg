# Synthetic temperature fixture

Include `SubgTemperature.h` and call `devices::subg::Temperature(sensor, payload)`. The result is an optional integer in hundredths of a degree Celsius. An empty result means no reading.

Use the synthetic five-byte payload 01 02 54 FF 83 with sensor 2. Byte 0 is version 1, byte 1 is the nonzero sensor ID and byte 2 is ASCII T. Bytes 3 and 4 encode -125 as a signed big-endian integer. Reject wrong versions, IDs, lengths and values outside -4000 through 12500. The caller verifies the source and frame integrity.
