# Changelog

本项目采用语义化版本思路；文档内容仍处于 alpha 阶段时，结论可能调整。

## [3.0.0-alpha.1] - 2026-07-18

### Added

- 初始化模块化 Markdown 仓库与 MkDocs 配置。
- 建立模型、Prompt、词典、Artist、Character、Checkpoint、LoRA、ComfyUI、生产流程、Schema 与 Benchmark 章节。
- 建立来源、声明、实验和页面状态规范。
- 加入 All-in-One 构建脚本与仓库验证脚本。
- 将用户提供的 v2.0 单文件初版归档到 `legacy/`。

### Corrected from v2.0 assumptions

- 官方 Anima 当前应分 Base、Aesthetic、Turbo 记录。
- 官方 Base 推荐设置不应笼统写成 20–30 steps；模型卡给出的基线为 30–50 steps、CFG 4–5。
- 官方模型定位不是写实生成；写实标签不应作为默认推荐。
- 官方许可证为非商业许可证，并受上游 NVIDIA 许可证条款影响。
