# Anima Bible

> 面向 Anima 动漫图像生成生态的长期维护型中文参考书、实验库与生产手册。

**当前阶段：v3.0.0-alpha.1（仓库骨架）**

本仓库不是简单的 Prompt 词表，而是把以下内容统一到一个可验证、可迭代的知识系统中：

- 模型原理、官方版本与派生模型档案
- Tag、Caption 与混合 Prompt 工程
- 艺术家、角色、镜头、光照和材质数据库
- LoRA 训练与 ComfyUI 生产工作流
- 可重复的横向评测和失败案例
- 面向 GPT、Claude、DeepSeek 等模型的 Anima Prompt Schema / DSL
- MkDocs 网站、单文件 Markdown 与后续 PDF 输出

## 快速开始

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

浏览器打开终端显示的本地地址，即可预览文档站。

生成单文件 Markdown：

```bash
python scripts/build_all_in_one.py
```

检查本地链接、页面状态和来源登记：

```bash
python scripts/validate_repo.py
```

## 内容状态

页面顶部统一使用以下状态：

- `stub`：仅有框架
- `draft`：已有内容，但未完成事实核验或实验
- `review`：等待交叉验证
- `verified`：有一手来源或可重复实验支持
- `deprecated`：过时，仅为历史记录

## 最重要的约束

1. **事实、社区经验和作者建议必须分开写。**
2. **涉及版本、参数、许可证和兼容性的陈述必须有来源与访问日期。**
3. **艺术家标签章节只记录模型行为和实验结果，不冒充艺术家本人或作品授权声明。**
4. **Anima 官方模型与衍生模型受许可证约束；使用前必须复核各自模型卡。**
5. **NSFW 内容只做技术差异与安全边界说明，不将露骨内容作为默认示例。**

## 仓库导航

- [阅读入口](docs/index.md)
- [路线图](ROADMAP.md)
- [如何与 ChatGPT 持续协作](COLLABORATION_WITH_CHATGPT.md)
- [来源与证据规范](research/source-policy.md)
- [旧版迁移说明](MIGRATION.md)
- [贡献指南](CONTRIBUTING.md)

## 来源起点

- Anima 官方模型卡：`https://huggingface.co/circlestone-labs/Anima`
- AnimaYume 模型卡：`https://huggingface.co/duongve/AnimaYume`
- MkDocs：`https://www.mkdocs.org/`
- Material for MkDocs：`https://squidfunk.github.io/mkdocs-material/`

完整来源登记见 [`research/sources.yaml`](research/sources.yaml)。
