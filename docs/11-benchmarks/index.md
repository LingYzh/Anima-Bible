---
title: Benchmark 规范
status: draft
last_verified: 2026-07-18
---


# Benchmark 规范

## 最小控制变量

- 固定模型文件与 Hash；
- 固定 Text encoder / VAE；
- 固定工作流和节点版本；
- 固定分辨率、Steps、CFG、Sampler、Scheduler；
- 使用预先声明的种子列表；
- 每个结论至少覆盖多个种子；
- 原图和元数据不可丢失。

## 评分维度

Prompt 遵循、身份保持、构图、肢体、风格、多样性、文本、速度、显存、失败率。
