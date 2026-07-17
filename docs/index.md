---
title: Anima Bible
status: draft
last_verified: 2026-07-18
---


# Anima Bible

这是一本围绕 Anima 的**可验证、可重复、可维护**的中文技术参考书。

## 当前已确认的官方基线

- Anima 是 CircleStone Labs 与 Comfy Org 合作开发的 2B 参数文生图模型，主要面向动漫、角色、插画和其他非写实艺术内容。
- 官方仓库当前区分 Anima-Base、Anima-Aesthetic 与 Anima-Turbo。
- Base / 常规版本的官方基线为 512²–1536²、30–50 steps、CFG 4–5；Turbo 建议 CFG 1、8–12 steps。
- 模型原生支持 ComfyUI，使用 Qwen 3 0.6B 文本编码器文件与 Qwen Image VAE 文件。
- Prompt 训练数据包含 Danbooru 风格 Tag、自然语言 Caption 及两者组合。
- 官方模型卡标注非商业许可证；商业与衍生使用必须复核最新许可证。

以上只是起点。所有章节会继续区分“官方说明”“可重复实验”“社区经验”和“待验证假设”。

## 建议阅读路线

1. [模型概览](01-model/index.md)
2. [混合 Prompt](02-prompting/hybrid-prompt.md)
3. [最小 ComfyUI 工作流](08-comfyui/minimal-workflow.md)
4. [Benchmark 规范](11-benchmarks/index.md)
5. [Prompt DSL](10-schema/index.md)
