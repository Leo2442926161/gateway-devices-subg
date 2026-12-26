# Sub-GHz 设备适配

Sub-GHz 是频段，具体帧格式取决于模组。本仓库提供合成的五字节示例，不声称兼容特定商业协议。调用方先用对应模组完成接收、完整性校验和来源验证。

包含 SubgTemperature.h，调用 `devices::subg::Temperature(sensor, payload)`。第一个字节为版本 1，第二个为非零传感器编号，第三个为 ASCII T，最后两字节为大端有符号温度。示例 `01 02 54 FF 83` 在编号为 2 时返回 −125，单位 0.01°C。错误版本、类型、长度、编号或超出 −40 至 125°C 时返回空。

## 编译与测试

```bash
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
```

需要 CMake 3.16 及 C++17 编译器。使用 CMake 3.16 时可在 build 目录执行 ctest。作为子项目接入时链接接口目标 devices_subg。测试使用公开或合成样本。提交规则见 [贡献指南](CONTRIBUTING.md)。新增代码采用 Apache-2.0。

## GitHub Actions

合并前须通过 `CI gate`。请阅读[仓库保护、检查及发布流程](docs/github.md)。
