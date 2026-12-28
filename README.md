# Sub-GHz 设备适配

Sub-GHz 是频段，具体帧格式取决于模组。本仓库提供合成的五字节示例，不声称兼容特定商业协议。调用方先用对应模组完成接收、完整性校验和来源验证。

包含 SubgTemperature.h，调用 `devices::subg::Temperature(sensor, payload)`。第一个字节为版本 1，第二个为非零传感器编号，第三个为 ASCII T，最后两字节为大端有符号温度。示例 `01 02 54 FF 83` 在编号为 2 时返回 −125，单位 0.01°C。错误版本、类型、长度、编号或超出 −40 至 125°C 时返回空。

## 本地开发

准备 CMake 3.16+、Python 3.11+ 和 C++17 编译器。以下操作仅使用合成样本。

```bash
cmake -S . -B build/all
cmake --build build/all
(cd build/all && ctest --output-on-failure)
python3 -B tests/test_samples.py
python3 -B tools/watch.py example.temperature
```

最后一条命令在保存后自动重新编译选中的样例并回放测试，按 Ctrl+C 停止。省略 ID 可验证全部样例。一次性单例构建可在配置时加 -DDEVICE_SAMPLE=example.temperature。引入头文件接口目标 devices_subg 时无需运行样例工具。

从 [温度样例](devices/example/temperature/README.md) 开始。另见[贡献指南](CONTRIBUTING.md)和[检查与发布](docs/github.md)。
