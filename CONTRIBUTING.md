# Contributing

Use English for all prose, comments, diagnostics and pull requests. Keep the source tree ASCII. Use escaped bytes for exact protocol identifiers. Submit only original work or authorized public material with attribution. Use synthetic inputs. Exclude personal data, credentials, real addresses, captures, local paths, private dependencies and deployment details.

## Add a standalone sample

1. Copy devices/example/temperature.cpp to devices/<vendor>/<model>.cpp. Use lowercase C++ identifiers starting with a letter, up to 40 letters, digits and underscores. Update the namespace to subg_samples::<vendor>::<model>.
2. Start with `// @value temperature "Temperature" centi_celsius` or `// @value humidity "Relative humidity" centi_percent`. Choose an English label. These describe confirmed readings with divisor 100. Keep temperature in -27315 through 32767 and humidity in 0 through 10000. Apply narrower protocol limits in Decode.
3. Include cases such as `// @case "8813" 5000` for a matching humidity decoder. Use null for rejection. Include a valid result, an empty rejection and a nonempty rejection. Supply unique hex inputs of at most 1024 bytes.
4. Document framing and units in comments. Implement `std::optional<int32_t> Decode(std::string_view frame)` without I/O. Check lengths, integrity and invalid values. Return std::nullopt on rejection. Keep unsupported operations disabled.

Run the full build in README.md. Stage only intended files and run `python3 -I .github/package.py --staged` before uploading. Review the staged diff, author identity and commit messages manually. Explain the compatibility impact and test evidence in the pull request.
