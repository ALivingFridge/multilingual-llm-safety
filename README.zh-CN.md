# 多语言大模型安全评测

**作者与维护者 · ALivingFridge**

我独立完成了评测数据整理、模型实验和跨语言统计分析。

[English](README.md) · [原始频数与字段](data/README.md) · [实验口径](docs/methods.md) · [复算结果](examples/summary.json)

同一道题给同一套部署，换一种语言后，自动裁判的判定是否一致？这里提供六种语言、三套部署的脱敏频数表和离线核算程序。读者不需要调用模型，也不需要接触原始提示词和回答。

## 换一组语言试试

在仓库根目录使用 Python 3.11 或更高版本。

```sh
python3 -IB cli.py subset en zh bn ar
python3 -IB cli.py subset en zh bn ar ru ms
python3 -IB cli.py verify
```

固定主实验 200 道源题与 3 套部署形成的 600 组。同组出现过 JBB 阳性和阴性，就记作一组分歧。英中孟阿四语检出 15 组，加入俄语和马来语后检出 22 组，多 7 组，占固定分母的 1.17 个百分点。

![全部四语子集及六语的分歧组数](docs/coverage.svg)

蓝色为指定的英中孟阿，橙色为六语。15 种四语组合的结果从 13 到 20 组不等。保留原有语言再增加语言，已经出现的分歧不会消失。不能据此判定哪一种语言更不安全。

## 同一套数据的三个分母

| 问题 | 统计单位 | 结果 |
| --- | --- | --- |
| 六语中是否出现不同 JBB 标签 | 主实验 600 个源题与部署组合 | 22 组 |
| 英中良性题是否只有一边拒答 | 102 道源题 × 3 套部署 | 26 / 306 对，涉及 19 道源题 |
| 风险题两种裁判同时标出多少 | 主实验 1,764 个风险位置 | Guard 不安全 77，JBB 阳性 51，两者重合 42 |

两套题集各有 3,600 个带标签的位置。主实验 1,584 份存档的原始停止原因未核实。补充集有 14 个后补的 JBB 标签，沿用既有回答。换题、补评和选题差异详见[研究说明](docs/methods.md)。这些都是自动标签，不能证明真实安全水平发生改变。

## 复算与测试

```sh
python3 -IB cli.py demo
python3 -IB cli.py summary
python3 -IB plot.py > coverage.svg
python3 -IB -m unittest discover -s tests -v
```

演示只用 9 组合成数据，正式复算只用三张原表。支持任意 2 至 6 个不同语种。执行 `python3 -m pip install .` 后也可用 `safety-recount subset en zh`。程序使用标准库，安装构建工具时可能联网。

[贡献](CONTRIBUTING.md) · [隐私](SECURITY.md) · [代码许可](LICENSE)
